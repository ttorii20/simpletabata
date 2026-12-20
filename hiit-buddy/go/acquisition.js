// Set only verified public identifiers here, after each release is available.
// Keep staging and the timer's other stores separate from HIIT Buddy.
const release = Object.freeze({
  playLive: false,
  appleId: '',
  providerToken: '',
  // Firebase hiit-buddy-graffiti / HIIT Buddy Web (stream 16578300593).
  measurementId: 'G-WF7268T6QK',
});

function destinations(search, config) {
  const input = new URLSearchParams(search);
  const minutes = input.get('min') === '5' ? '5' : '1';
  const media = new Map([
    ['line', 'message'], ['tiktok', 'social'], ['instagram', 'social'],
    ['youtube', 'social'], ['x', 'social'], ['website', 'referral'], ['qr', 'offline'],
  ]);
  const campaigns = ['line_1', 'line_5', 'mio_bo', 'mio_dream', 'profile', 'launch'];
  const one = key => input.getAll(key).length === 1 && input.get(key);
  const source = media.has(one('utm_source')) ? one('utm_source') : 'website';
  const campaign = campaigns.includes(one('utm_campaign')) ? one('utm_campaign') : 'go';
  const medium = media.get(source);
  const tag = new URLSearchParams({utm_source:source,utm_medium:medium,utm_campaign:campaign});
  const link = new URL('hiitbuddy://go');
  link.searchParams.set('min', minutes);
  if (minutes === '1' && input.get('buddy') === 'bo') link.searchParams.set('buddy','bo');
  if (media.has(one('utm_source')) && campaign !== 'go') tag.forEach((value,key) => link.searchParams.set(key,value));
  const play = new URL('https://play.google.com/store/apps/details');
  play.searchParams.set('id','llc.graffiti.hiitbuddy');
  play.searchParams.set('referrer',tag.toString());
  const apple = new URL('https://apps.apple.com/app/id' + config.appleId);
  const verified = /^[1-9][0-9]{5,14}$/.test(config.appleId);
  if (/^[1-9][0-9]{0,15}$/.test(config.providerToken)) {
    apple.search = new URLSearchParams({pt:config.providerToken,ct:source+'_'+campaign,mt:'8'}).toString();
  }
  return {minutes, source, medium, campaign, go:link.href,
    play:config.playLive === true ? play.href : null, apple:verified ? apple.href : null};
}

function mount(config) {
  const byId = id => document.getElementById(id);
  const target = destinations(location.search, config);
  // Keep the handoff local. Do not copy it into store referrals, the
  // analytics URL, or the consent event. The app verifies the actual menu.
  const fragment = location.hash || '';
  const menu = /^#menu-[a-z0-9]{1,32}-[0-3]-(bo|rin|kai|violet)$/.test(fragment) ? fragment.slice(1) : '';
  const invalid = fragment.startsWith('#menu-') && !menu;
  const ja = /^ja\b/i.test(navigator.language || '');
  document.documentElement.lang = ja ? 'ja' : 'en';
  byId('len').textContent = invalid ? (ja ? 'メニューを開けません。' : 'Invalid workout link.')
    : menu ? (ja ? '相棒のおすすめをホームで選択' : 'Select your buddy’s workout on Home')
    : target.minutes + (ja ? '分' : ' min');
  byId('go').textContent = ja ? 'アプリで開く' : 'Open the app';
  if (!target.play && !target.apple) byId('soon').textContent = ja ? 'ストアでの公開準備中です' : 'Coming soon to app stores';
  const fields = {entry_source:target.source,entry_campaign:target.campaign};
  let send = () => {};
  for (const key of ['go','apple','play']) {
    if (invalid && key === 'go') {
      byId(key).hidden = true;
      continue;
    }
    if (!target[key]) continue;
    const link = byId(key);
    link.href = key === 'go' && menu ? 'hiitbuddy://go?menu=' + menu : target[key];
    link.hidden = false;
    link.addEventListener('click', () => send(key === 'go' ? 'hb_open_click' : 'hb_store_click', {destination:key}));
  }
  // A bad/missing Web ID or a blocked tag must never block the app or store.
  const id = config.measurementId;
  if (!/^G-[A-Z0-9]{6,20}$/.test(id) || location.origin !== 'https://simpletabata.com') return;
  const opt = byId('opt');
  byId('optLabel').textContent = ja
    ? 'このページの流入元とクリックの分析に協力する（任意・Google Analytics）'
    : 'Share campaign and click data on this page with Google Analytics (optional)';
  byId('choice').hidden = false;
  opt.checked = false;
  let initialized = false;
  function tag() { window.dataLayer.push(arguments); }
  opt.addEventListener('change', () => {
    window['ga-disable-' + id] = !opt.checked;
    if (!opt.checked) {
      send = () => {};
      if (initialized) tag('consent','update',{analytics_storage:'denied'});
      return;
    }
    if (!initialized) {
      // Analytics can read location.href directly (including auto events).
      // The handoff already has its own safe parameters. Keep only the same
      // allowlisted values in the address bar, including on a reload.
      const clean = new URL('https://simpletabata.com/hiit-buddy/go/');
      if (!menu && !invalid) clean.search = new URL(target.go).search;
      try {
        window.history.replaceState(window.history.state, '', clean.href);
      } catch {
        opt.checked = false;
        return;
      }
      initialized = true;
      window.dataLayer = window.dataLayer || [];
      window.gtag = tag;
      tag('consent','default',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
      tag('set', {page_location:clean.href, page_referrer:'', send_page_view:false});
      tag('js',new Date());
      tag('config',id,{
        send_page_view:false,allow_ad_personalization_signals:false,allow_google_signals:false,
        page_location:clean.href,page_referrer:'',
        campaign_source:target.source,campaign_medium:target.medium,campaign_name:target.campaign,
      });
      const script = document.createElement('script');
      script.async = true;
      script.referrerPolicy = 'no-referrer';
      script.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
      document.head.appendChild(script);
      tag('event','hb_landing',{...fields,send_to:id});
    } else tag('consent','update',{analytics_storage:'granted'});
    send = (event, extra) => tag('event',event,{...fields,...extra,send_to:id});
  });
}

if (typeof document !== 'undefined') mount(release);
