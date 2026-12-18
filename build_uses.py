#!/usr/bin/env python3
"""Writes the pages that answer one question each: boxing rounds, a class or
a team, no connection, a beep instead of a voice, free with no subscription,
music playing, Android, the simplest timer, a comparison with other apps, and
a New Year challenge for January.

    python3 build_uses.py .

Each page exists in English and Japanese, written here, and in French and
German, Italian and Spanish, translated from the English in uses_<lang>.py. It says only what the main pages
already say about the app, arranged around the one use. When a fact changes
on the main pages, change it here too and run this again.
"""
import html
import json
import sys
from pathlib import Path

SITE = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
BASE = "https://simpletabata.com"
UPDATED = {"en": "28 November 2026", "ja": "2026年11月28日", "fr": "28 novembre 2026", "de": "28. November 2026", "it": "28 novembre 2026", "es": "28 de noviembre de 2026"}
MODIFIED = {l: "2026-11-28" for l in ("en", "ja", "fr", "de", "it", "es")}
LANGS = ("en", "ja", "fr", "de", "it", "es")
# Pages written later than the rest carry their own dates: slug -> (dateModified, footer date by language).
PAGE_DATES = {
    "tabata-timer-apps-compared": ("2026-12-06", {"en": "6 December 2026", "ja": "2026年12月6日", "fr": "6 décembre 2026", "de": "6. Dezember 2026", "it": "6 dicembre 2026", "es": "6 de diciembre de 2026"}),
    "new-year-tabata-challenge": ("2026-12-05", {"en": "5 December 2026", "ja": "2026年12月5日", "fr": "5 décembre 2026", "de": "5. Dezember 2026", "it": "5 dicembre 2026", "es": "5 de diciembre de 2026"}),
}
NAMES = {"en": "English", "ja": "日本語", "fr": "Français", "de": "Deutsch", "it": "Italiano", "es": "Español"}

STYLE = """  :root { --ink:#1c1c1e; --muted:#6b6b70; --rule:#e4e4e7; --bg:#fff; --accent:#c9b817; --card:#f6f6f7; }
  @media (prefers-color-scheme: dark) {
    :root { --ink:#ececef; --muted:#9a9aa0; --rule:#303034; --bg:#131315; --card:#1c1c20; }
  }
  * { box-sizing:border-box; }
  body {
    margin:0; padding:3rem 1.25rem 5rem;
    background:var(--bg); color:var(--ink);
    font:16px/1.75 -apple-system, BlinkMacSystemFont, "Hiragino Sans", "Noto Sans JP", sans-serif;
  }
  main { max-width:44rem; margin:0 auto; }
  .lang { font-size:.875rem; color:var(--muted); margin:0 0 2.5rem; }
  .lang a { display:inline-block; margin-right:.75rem; }
  header { display:flex; gap:1.25rem; align-items:center; margin:0 0 1.5rem; }
  header img { width:64px; height:64px; border-radius:15px; flex:none; }
  h1 { font-size:1.5rem; line-height:1.35; margin:0 0 .25rem; letter-spacing:-.01em; }
  .by { color:var(--muted); font-size:.9rem; margin:0; }
  .lede { font-size:1.1rem; }
  h2 { font-size:1.1rem; margin:2.75rem 0 .6rem; padding-top:1.5rem; border-top:1px solid var(--rule); }
  h3 { font-size:1rem; margin:1.6rem 0 .3rem; }
  ul, ol { padding-left:1.25rem; }
  li { margin:.4rem 0; }
  a { color:inherit; text-decoration-color:var(--accent); text-underline-offset:3px; }
  .get { display:flex; flex-wrap:wrap; gap:.75rem; margin:1.75rem 0 0; }
  .get a {
    display:inline-block; padding:.6rem 1.1rem; border-radius:10px;
    background:var(--ink); color:var(--bg); text-decoration:none; font-weight:600; font-size:.95rem;
  }
  .tablewrap { overflow-x:auto; }
  table { border-collapse:collapse; width:100%; margin:1rem 0; font-size:.92rem; }
  th, td { text-align:left; padding:.55rem .6rem; border-bottom:1px solid var(--rule); vertical-align:top; }
  th { font-weight:600; color:var(--muted); }
  tr > th:first-child { min-width:5.5em; }
  footer { margin-top:4rem; padding-top:1.5rem; border-top:1px solid var(--rule); color:var(--muted); font-size:.85rem; }
  footer a { margin-right:1rem; }"""

UI = {
    "en": dict(
        home="/", app="Tabata &amp; HIIT Interval Timer", app_plain="Tabata & HIIT Interval Timer",
        by="by Takahiro Torii · iPhone, iPad and Android · free",
        ios="Download on the App Store", ios_url="https://apps.apple.com/app/id1166542235",
        play="Get it on Google Play",
        questions="Questions", related="Other uses", get="Get the app",
        about="About the app", timer="Timer in your browser", timer_url="/timer/",
        privacy="Privacy Policy", contact="Contact", updated="Last updated",
        alt="Tabata &amp; HIIT Interval Timer app icon",
    ),
    "ja": dict(
        home="/ja/", app="HIIT &amp; Tabata Timer - タバタタイマー", app_plain="HIIT & Tabata Timer - タバタタイマー",
        by="開発: Takahiro Torii ・ iPhone / iPad / Android ・ 無料",
        ios="App Store でダウンロード", ios_url="https://apps.apple.com/jp/app/id1166542235",
        play="Google Play で入手",
        questions="よくある質問", related="ほかの使い方", get="ダウンロード",
        about="アプリの説明", timer="ブラウザ版タイマー", timer_url="/timer/ja/",
        privacy="プライバシーポリシー", contact="お問い合わせ", updated="最終更新",
        alt="HIIT &amp; Tabata Timer - タバタタイマー のアイコン",
    ),
    "fr": dict(
        home="/fr/", app="Minuteur Sport HIIT &amp; Tabata", app_plain="Minuteur Sport HIIT & Tabata",
        by="par Takahiro Torii · iPhone, iPad et Android · gratuit",
        ios="Télécharger dans l'App Store", ios_url="https://apps.apple.com/fr/app/id1166542235",
        play="Disponible sur Google Play",
        questions="Questions", related="Autres usages", get="Obtenir l'app",
        about="Présentation de l'app", timer="Minuteur dans le navigateur", timer_url="/timer/fr/",
        privacy="Politique de confidentialité", contact="Contact", updated="Dernière mise à jour :",
        alt="Icône de l'app Minuteur Sport HIIT &amp; Tabata",
    ),
    "de": dict(
        home="/de/", app="Intervall-Timer HIIT &amp; Tabata", app_plain="Intervall-Timer HIIT & Tabata",
        by="von Takahiro Torii · iPhone, iPad und Android · kostenlos",
        ios="Laden im App Store", ios_url="https://apps.apple.com/de/app/id1166542235",
        play="Jetzt bei Google Play",
        questions="Fragen", related="Weitere Einsatzzwecke", get="App laden",
        about="Über die App", timer="Timer im Browser", timer_url="/timer/de/",
        privacy="Datenschutzerklärung", contact="Kontakt", updated="Zuletzt aktualisiert:",
        alt="App-Symbol von Intervall-Timer HIIT &amp; Tabata",
    ),
    "it": dict(
        home="/it/", app="Timer HIIT Tabata Allenamento", app_plain="Timer HIIT Tabata Allenamento",
        by="di Takahiro Torii · iPhone, iPad e Android · gratis",
        ios="Scarica su App Store", ios_url="https://apps.apple.com/it/app/id1166542235",
        play="Disponibile su Google Play",
        questions="Domande", related="Altri usi", get="Scarica l'app",
        about="Informazioni sull'app", timer="Timer nel browser", timer_url="/timer/it/",
        privacy="Informativa sulla privacy", contact="Contatto", updated="Ultimo aggiornamento:",
        alt="Icona dell'app Timer HIIT Tabata Allenamento",
    ),
    "es": dict(
        home="/es/", app="HIIT Tabata Temporizador", app_plain="HIIT Tabata Temporizador",
        by="de Takahiro Torii · iPhone, iPad y Android · gratis",
        ios="Descargar en el App Store", ios_url="https://apps.apple.com/es/app/id1166542235",
        play="Disponible en Google Play",
        questions="Preguntas", related="Otros usos", get="Descargar la app",
        about="Sobre la app", timer="Temporizador en el navegador", timer_url="/timer/es/",
        privacy="Política de privacidad", contact="Contacto", updated="Última actualización:",
        alt="Icono de la app HIIT Tabata Temporizador",
    ),
}

# slug -> language -> page. "body" is HTML; "faq" is plain text, used both on
# the page and in the structured data.
PAGES = {
    "boxing-round-timer": {
        "en": dict(
            short="Boxing round timer",
            title="Free boxing round timer, iPhone and Android: 3-min rounds, 1-min rest",
            desc="Set 3-minute rounds and 1-minute rests in Tabata & HIIT Interval Timer, a free app. Rounds up to 5 minutes, up to 40 rounds, voice or beep, no subscription.",
            h1="A free boxing round timer: three-minute rounds, one-minute rests",
            lede="Tabata &amp; HIIT Interval Timer times boxing rounds on iPhone, iPad and Android. A round can be up to five minutes and a rest up to two, for 2 to 40 rounds, so three-minute rounds with a one-minute rest can be set directly. It is free, with no subscription and no account.",
            body="""
  <h2>How to set it</h2>
  <ol>
    <li>Open Settings and set the work time to 180 seconds. That is one round.</li>
    <li>Set the rest time to 60 seconds.</li>
    <li>Set the number of sets to the number of rounds, for example 12.</li>
    <li>Press start. The ready time, 10 seconds by default, runs first.</li>
  </ol>
  <p>The phone can go in a pocket or on the floor. The timer keeps running with the screen locked, and on iOS 16.1 or later the remaining time shows on the Lock Screen.</p>

  <h2>Common round settings</h2>
  <div class="tablewrap">
  <table>
    <tr><th>Use</th><th>Work</th><th>Rest</th><th>Sets</th></tr>
    <tr><td>Three-minute rounds</td><td>180 s</td><td>60 s</td><td>3 to 12</td></tr>
    <tr><td>Two-minute rounds</td><td>120 s</td><td>60 s</td><td>3 to 6</td></tr>
    <tr><td>Five-minute rounds, for grappling or MMA</td><td>300 s</td><td>60 s</td><td>3 to 5</td></tr>
    <tr><td>Heavy bag intervals</td><td>30 s</td><td>30 s</td><td>10 to 20</td></tr>
    <tr><td>Skipping</td><td>60 s</td><td>20 s</td><td>10</td></tr>
  </table>
  </div>
  <p>Work time can be 5 to 60 seconds in steps of five, 70 to 120 in steps of ten, or 150, 180, 210, 240, 270 or 300 seconds. Rest and ready time stop at 120 seconds.</p>
  <p>Up to five timers can be saved, so sparring rounds, bag work and skipping can each keep their own numbers. Swipe left or right on the main screen to switch.</p>

  <h2>Hearing it in a gym</h2>
  <p>Under Sound in Settings, choose a female voice, a male voice, or one of three beeps: sharp, soft or whistle. A beep carries further than a voice over bags and music. The sound plays at the phone's media volume, so a Bluetooth speaker makes it as loud as the speaker. Music keeps playing underneath at its own volume.</p>

  <h2>What it does not do</h2>
  <ul>
    <li>Every round is the same length, and every rest is the same length. A session with rounds of different lengths needs a fuller interval timer.</li>
    <li>There is no Apple Watch app.</li>
    <li>The spoken cues are in English. The beeps have no language.</li>
  </ul>""",
            faq=[
                ("Can it time three-minute boxing rounds?", "Yes, on iPhone, iPad and Android. Set the work time to 180 seconds and the rest time to 60 seconds, and set the number of sets to the number of rounds. Work time goes up to 300 seconds, rest up to 120 seconds, and there can be 2 to 40 rounds."),
                ("Is the boxing round timer free?", "Yes. Every feature is free, with no subscription and no account. There is one small banner ad at the bottom of the screen and no full-screen or video ads. On iPhone and iPad, an optional one-time purchase removes it; on Android there are no in-app purchases."),
                ("Does it keep timing rounds with the screen locked?", "Yes. It keeps counting and sounding in the background and with the screen locked. On iPhone with iOS 16.1 or later the remaining time and a stop button show on the Lock Screen."),
                ("Can I use it for MMA or grappling rounds?", "Yes. A round can be up to five minutes (300 seconds) with a rest of up to two minutes."),
                ("Does the Android version time three-minute rounds?", "Yes. Since version 1.8.2 the Android app has the same ranges as the iPhone app: work up to 300 seconds, rest up to 120 seconds and 2 to 40 rounds."),
            ],
        ),
        "ja": dict(
            short="ボクシングのラウンドタイマー",
            title="ボクシングの3分ラウンドを計れる無料タイマー（iPhone・Android）｜タバタタイマー",
            desc="HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）で、3分ラウンド・1分休憩をそのまま設定できます。1ラウンド最大5分、最大40ラウンド、音声またはビープ音。無料、サブスクなし。",
            h1="ボクシングの3分ラウンドを計れる無料タイマー",
            lede="HIIT &amp; Tabata Timer - タバタタイマー は、iPhone・iPad・Android でボクシングのラウンドを計れます。1ラウンドは最大5分、休憩は最大2分、ラウンド数は2〜40なので、3分ラウンド・1分休憩をそのまま設定できます。無料で、サブスクリプションもアカウント登録もありません。",
            body="""
  <h2>設定のしかた</h2>
  <ol>
    <li>設定を開き、運動時間を180秒にします。これが1ラウンドです。</li>
    <li>休憩時間を60秒にします。</li>
    <li>セット数をラウンド数にします。たとえば12です。</li>
    <li>スタートを押します。最初に準備時間（初期設定は10秒）が流れます。</li>
  </ol>
  <p>スマートフォンはポケットに入れても床に置いてもかまいません。画面をロックしても動き続け、iOS 16.1 以降ではロック画面に残り時間が出ます。</p>

  <h2>よく使われる設定</h2>
  <div class="tablewrap">
  <table>
    <tr><th>用途</th><th>運動</th><th>休憩</th><th>セット数</th></tr>
    <tr><td>3分ラウンド</td><td>180秒</td><td>60秒</td><td>3〜12</td></tr>
    <tr><td>2分ラウンド</td><td>120秒</td><td>60秒</td><td>3〜6</td></tr>
    <tr><td>5分ラウンド（グラップリング、総合格闘技）</td><td>300秒</td><td>60秒</td><td>3〜5</td></tr>
    <tr><td>サンドバッグのインターバル</td><td>30秒</td><td>30秒</td><td>10〜20</td></tr>
    <tr><td>縄跳び</td><td>60秒</td><td>20秒</td><td>10</td></tr>
  </table>
  </div>
  <p>運動時間は、5〜60秒が5秒刻み、70〜120秒が10秒刻み、その先は150・180・210・240・270・300秒から選べます。休憩時間と準備時間は120秒までです。</p>
  <p>タイマーを5つまで保存できるので、スパーリング用、サンドバッグ用、縄跳び用と別々の秒数を持たせられます。メイン画面を左右にスワイプして切り替えます。</p>

  <h2>ジムで聞こえるようにする</h2>
  <p>設定の「Sound」で、女性の声・男性の声・3種類のビープ音（シャープ、ソフト、ホイッスル）から選べます。ビープ音は、サンドバッグの音や音楽の中でも声より通ります。音はスマートフォンのメディア音量で鳴るので、Bluetooth スピーカーにつなげばスピーカーの音量で鳴ります。流している音楽は止まらず、音量もそのままです。</p>

  <h2>できないこと</h2>
  <ul>
    <li>すべてのラウンドが同じ長さ、すべての休憩が同じ長さです。ラウンドごとに長さを変えたい場合は、多機能なインターバルタイマーが向いています。</li>
    <li>Apple Watch のアプリはありません。</li>
    <li>掛け声は英語です。ビープ音は言語に関係なく使えます。</li>
  </ul>""",
            faq=[
                ("ボクシングの3分ラウンドを計れますか？", "はい、iPhone・iPad・Android で計れます。運動時間を180秒、休憩時間を60秒にして、セット数をラウンド数に合わせます。運動時間は300秒まで、休憩は120秒まで、ラウンド数は2〜40です。"),
                ("無料で使えますか？", "はい。すべての機能が無料で、サブスクリプション・アカウント登録はありません。広告は画面下の小さなバナー1つだけで、全画面広告や動画広告は出ません。iPhone・iPad では任意の買い切り購入でバナーを消せます。Android にアプリ内課金はありません。"),
                ("画面をロックしてもラウンドを計り続けますか？", "はい。バックグラウンドでも画面ロック中でも、カウントと音は続きます。iOS 16.1 以降の iPhone では、ロック画面に残り時間と停止ボタンが出ます。"),
                ("総合格闘技やグラップリングの5分ラウンドにも使えますか？", "はい。1ラウンドは最大5分（300秒）、休憩は最大2分まで設定できます。"),
                ("Android 版で3分ラウンドは計れますか？", "計れます。バージョン 1.8.2 から、Android 版の設定範囲は iPhone 版と同じで、運動時間は300秒まで、休憩は120秒まで、ラウンド数は2〜40です。"),
            ],
        ),
    },
    "team-practice-timer": {
        "en": dict(
            short="Timer for a class or a team",
            title="Interval timer for a class or team practice: loud beeps via a speaker",
            desc="Run circuits, shuttles and stations for a whole group with Tabata & HIIT Interval Timer, a free app. Connect a Bluetooth speaker and choose a whistle beep.",
            h1="An interval timer for a class or a team practice",
            lede="Tabata &amp; HIIT Interval Timer can run the clock for a whole group. Connect the phone to a Bluetooth speaker, choose a beep, press start and leave it on the bench: everyone hears when to go and when to stop. It is free, with no subscription and no account.",
            body="""
  <h2>How to set it up for a group</h2>
  <ol>
    <li>Connect the phone or iPad to a Bluetooth speaker.</li>
    <li>In Settings, under Sound, choose a beep. There are three: sharp, soft and whistle. Tap one to hear it through the speaker.</li>
    <li>Turn up the media volume on the phone and then on the speaker.</li>
    <li>Set the work time, the rest time and the number of sets, and press start.</li>
  </ol>
  <p>The sound plays at the phone's media volume, so it is as loud as the speaker it is connected to. The app cannot make a phone louder than its own maximum, which is why a hall or a pitch needs a speaker.</p>

  <h2>Why a beep and not a voice</h2>
  <p>A beep cuts through shouting, bouncing balls and music better than a voice, and it needs no translation. The voices speak English; the beeps work for any group.</p>

  <h2>Settings that suit a group</h2>
  <div class="tablewrap">
  <table>
    <tr><th>Use</th><th>Work</th><th>Rest</th><th>Sets</th></tr>
    <tr><td>Station circuit, rest is the change-over</td><td>30 s</td><td>15 s</td><td>one per station, repeated</td></tr>
    <tr><td>Tabata as a group</td><td>20 s</td><td>10 s</td><td>8</td></tr>
    <tr><td>Shuttle runs or sprints</td><td>20 s</td><td>40 s</td><td>10</td></tr>
    <tr><td>Core circuit</td><td>40 s</td><td>20 s</td><td>6 to 10</td></tr>
    <tr><td>Three-minute drills</td><td>180 s</td><td>60 s</td><td>4 to 6</td></tr>
  </table>
  </div>
  <p>Work time goes from 5 to 300 seconds, rest from 5 to 120 seconds, and a session can be 2 to 40 sets. Up to five timers can be saved, so the warm-up, the circuit and the sprints can each keep their own numbers; swipe to switch between them.</p>

  <h2>During the session</h2>
  <ul>
    <li>The timer keeps running with the screen locked, so the phone can stay on the bench.</li>
    <li>Music from the same phone keeps playing at its own volume, with the beep over it.</li>
    <li>It works without an internet connection, in a gym with no signal or on a field.</li>
  </ul>

  <h2>What it does not do</h2>
  <ul>
    <li>Every set uses the same work and rest time. A session with a different length for each station needs a fuller interval timer.</li>
    <li>There is no exercise library, and no list of names or scores.</li>
  </ul>""",
            faq=[
                ("Is it loud enough for a class or a team practice?", "The cues play at the phone's media volume, so they are as loud as the phone or the speaker it is connected to. For a hall or a pitch, connect a Bluetooth speaker and choose a beep under Sound in Settings: a beep cuts through noise better than a voice."),
                ("Can the app make the phone louder?", "No. It already plays at the phone's maximum media volume. To go louder, connect a Bluetooth speaker."),
                ("Does it have a whistle sound?", "Yes, on iPhone, iPad and Android. Under Sound in Settings there are three beeps: sharp, soft and whistle."),
                ("Does it cost anything for a school or a club?", "No. Every feature is free, with no subscription and no account. There is one small banner ad at the bottom of the screen and no full-screen or video ads. On iPhone and iPad, an optional one-time purchase removes it; on Android there are no in-app purchases."),
                ("Does it work on a field with no signal?", "Yes. The timer, the voice and the beeps all work without an internet connection."),
            ],
        ),
        "ja": dict(
            short="部活・クラス用のタイマー",
            title="部活やクラスで使えるインターバルタイマー｜スピーカーからホイッスル音｜タバタタイマー",
            desc="HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、サーキットやダッシュの合図を全員に聞かせられます。Bluetooth スピーカーにつないでホイッスル音を選ぶだけ。無料、登録なし。",
            h1="部活やクラスで使えるインターバルタイマー",
            lede="HIIT &amp; Tabata Timer - タバタタイマー は、チーム全員の合図として使えます。スマートフォンを Bluetooth スピーカーにつなぎ、ビープ音を選んでスタートを押したら、ベンチに置いておくだけです。始めと終わりが全員に聞こえます。無料で、サブスクリプションもアカウント登録もありません。",
            body="""
  <h2>大人数で使うときの準備</h2>
  <ol>
    <li>スマートフォンか iPad を Bluetooth スピーカーにつなぎます。</li>
    <li>設定の「Sound」でビープ音を選びます。シャープ、ソフト、ホイッスルの3種類があり、タップするとスピーカーから試聴できます。</li>
    <li>スマートフォンのメディア音量を上げ、次にスピーカーの音量を上げます。</li>
    <li>運動時間・休憩時間・セット数を決めて、スタートを押します。</li>
  </ol>
  <p>音はスマートフォンのメディア音量で鳴るので、大きさはつないだスピーカーしだいです。アプリの側で本体の最大音量より大きくすることはできません。体育館やグラウンドではスピーカーが必要です。</p>

  <h2>声よりビープ音がよい理由</h2>
  <p>ビープ音は、掛け声やボールの音、音楽の中でも声より通ります。掛け声は英語ですが、ビープ音なら誰にでも伝わります。</p>

  <h2>部活で使いやすい設定</h2>
  <div class="tablewrap">
  <table>
    <tr><th>用途</th><th>運動</th><th>休憩</th><th>セット数</th></tr>
    <tr><td>サーキット（休憩の間に移動）</td><td>30秒</td><td>15秒</td><td>種目数 × 周回数</td></tr>
    <tr><td>全員でタバタ式</td><td>20秒</td><td>10秒</td><td>8</td></tr>
    <tr><td>ダッシュ、シャトルラン</td><td>20秒</td><td>40秒</td><td>10</td></tr>
    <tr><td>体幹トレーニング</td><td>40秒</td><td>20秒</td><td>6〜10</td></tr>
    <tr><td>3分間の練習メニュー</td><td>180秒</td><td>60秒</td><td>4〜6</td></tr>
  </table>
  </div>
  <p>運動時間は5〜300秒、休憩時間は5〜120秒、セット数は2〜40です。タイマーは5つまで保存できるので、アップ用、サーキット用、ダッシュ用と分けておけます。スワイプで切り替えます。</p>

  <h2>練習中</h2>
  <ul>
    <li>画面をロックしても動き続けるので、ベンチに置いたままで大丈夫です。</li>
    <li>同じスマートフォンで流している音楽は止まらず、その上にビープ音が重なります。</li>
    <li>インターネットにつながっていなくても動きます。電波の届かない体育館やグラウンドでも使えます。</li>
  </ul>

  <h2>できないこと</h2>
  <ul>
    <li>すべてのセットが同じ運動時間・休憩時間です。種目ごとに秒数を変えたい場合は、多機能なインターバルタイマーが向いています。</li>
    <li>種目の解説や、名前・記録をつける機能はありません。</li>
  </ul>""",
            faq=[
                ("部活やクラスで使える音量ですか？", "合図はスマートフォンのメディア音量で鳴るので、音の大きさは本体か、つないだスピーカーしだいです。体育館やグラウンドでは Bluetooth スピーカーにつなぎ、設定の「Sound」でビープ音を選ぶのがおすすめです。ビープ音は声より騒音の中で通ります。"),
                ("アプリで音量をもっと大きくできますか？", "できません。すでにスマートフォンのメディア音量の最大で鳴らしています。それより大きくするには、Bluetooth スピーカーにつないでください。"),
                ("ホイッスルの音はありますか？", "はい、iPhone・iPad・Android にあります。設定の「Sound」で、シャープ、ソフト、ホイッスルの3種類のビープ音から選べます。"),
                ("学校や部活で使うのに料金はかかりますか？", "かかりません。すべての機能が無料で、サブスクリプション・アカウント登録はありません。広告は画面下の小さなバナー1つだけで、全画面広告や動画広告は出ません。iPhone・iPad では任意の買い切り購入でバナーを消せます。Android にアプリ内課金はありません。"),
                ("電波の届かないグラウンドでも使えますか？", "はい。タイマーも音声もビープ音も、インターネットにつながっていなくても動きます。"),
            ],
        ),
    },
    "offline-interval-timer": {
        "en": dict(
            short="Offline interval timer",
            title="An interval timer that works offline: no connection, no account",
            desc="Tabata & HIIT Interval Timer works with no internet connection: the timer, voice and beeps all run offline. No account. Free for iPhone, iPad and Android.",
            h1="An interval timer that works offline",
            lede="Tabata &amp; HIIT Interval Timer works without an internet connection. The timer, the voice and the beeps all run offline, and there is no account to sign in to, so it starts the same way in a basement gym, on a field or in airplane mode. It is free for iPhone, iPad and Android.",
            body="""
  <h2>What works without a connection</h2>
  <ul>
    <li>The timer itself: ready time, work time, rest time and sets.</li>
    <li>The spoken countdown, in a female or a male voice.</li>
    <li>The three beeps: sharp, soft and whistle.</li>
    <li>Running in the background and with the screen locked.</li>
  </ul>

  <h2>What a connection is used for</h2>
  <p>Only three things: the small banner ad at the bottom of the screen, anonymous usage statistics, and the workout history. None of them is needed to run a workout.</p>

  <h2>Nothing to sign in to</h2>
  <p>There is no account, no sign-up and no subscription to check, so nothing waits for a server when you press start. The app does not use location, contacts, the camera or the microphone.</p>

  <h2>Where that matters</h2>
  <ul>
    <li>Basement gyms and garages with no signal</li>
    <li>Fields, tracks and trails</li>
    <li>Travelling without a data plan</li>
    <li>Airplane mode, to train without notifications</li>
  </ul>

  <h2>At a glance</h2>
  <div class="tablewrap">
  <table>
    <tr><th>Price</th><td>Free. No subscription, no account. On iPhone and iPad, an optional one-time purchase removes the banner ad. On Android there are no in-app purchases.</td></tr>
    <tr><th>Platforms</th><td>iPhone and iPad (iOS 15 or later), Android (8.0 or later)</td></tr>
    <tr><th>Ranges</th><td>Work 5–300 s, ready and rest 5–120 s, 2–40 sets, on iPhone and Android</td></tr>
    <tr><th>Ads</th><td>One small banner. No full-screen or video ads.</td></tr>
  </table>
  </div>""",
            faq=[
                ("Does the interval timer work without an internet connection?", "Yes. The timer, the voice and the beeps all work offline. A connection is used only for the banner ad, anonymous usage statistics and the workout history."),
                ("Does it work in airplane mode?", "Yes. Nothing the timer needs comes from the network, so it counts and sounds the same in airplane mode."),
                ("Do I need an account?", "No. There is no account and no sign-up, on iPhone, iPad or Android."),
                ("Does it keep running with the screen off?", "Yes. It keeps counting and sounding in the background and with the screen locked."),
            ],
        ),
        "ja": dict(
            short="オフラインで使えるタイマー",
            title="オフラインで使えるインターバルタイマー｜通信なし・登録なし｜タバタタイマー",
            desc="HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、インターネットにつながっていなくても使えます。タイマーも音声もビープ音もオフラインで動き、アカウント登録もありません。iPhone・iPad・Android、無料。",
            h1="オフラインで使えるインターバルタイマー",
            lede="HIIT &amp; Tabata Timer - タバタタイマー は、インターネットにつながっていなくても使えます。タイマーも音声もビープ音もオフラインで動き、ログインするアカウントもありません。地下のジムでも、グラウンドでも、機内モードでも、同じように始められます。iPhone・iPad・Android 向けで、無料です。",
            body="""
  <h2>通信なしで動くもの</h2>
  <ul>
    <li>タイマー本体（準備時間・運動時間・休憩時間・セット数）</li>
    <li>女性・男性の音声によるカウントダウン</li>
    <li>3種類のビープ音（シャープ、ソフト、ホイッスル）</li>
    <li>バックグラウンドと画面ロック中の動作</li>
  </ul>

  <h2>通信を使うもの</h2>
  <p>画面下の小さなバナー広告、匿名の利用統計、ワークアウト履歴の3つだけです。どれもトレーニングを始めるのには必要ありません。</p>

  <h2>ログインがありません</h2>
  <p>アカウント登録も、確認が必要なサブスクリプションもないので、スタートを押すときにサーバーの応答を待つことがありません。位置情報・連絡先・カメラ・マイクも使いません。</p>

  <h2>こんな場所で役に立ちます</h2>
  <ul>
    <li>電波の届かない地下のジムやガレージ</li>
    <li>グラウンド、陸上トラック、山道</li>
    <li>データ通信なしでの旅行中</li>
    <li>通知を止めて集中したいときの機内モード</li>
  </ul>

  <h2>概要</h2>
  <div class="tablewrap">
  <table>
    <tr><th>価格</th><td>無料。サブスク・アカウント登録なし。iPhone・iPad では任意の買い切り購入でバナー広告を消せます。Android にアプリ内課金はありません。</td></tr>
    <tr><th>対応機種</th><td>iPhone・iPad（iOS 15 以降）、Android（8.0 以降）</td></tr>
    <tr><th>設定範囲</th><td>運動5〜300秒、準備・休憩5〜120秒、2〜40セット（iPhone・Android 共通）</td></tr>
    <tr><th>広告</th><td>小さなバナー1つだけ。全画面広告・動画広告はありません。</td></tr>
  </table>
  </div>""",
            faq=[
                ("インターネットにつながっていなくても使えますか？", "はい。タイマーも音声もビープ音もオフラインで動きます。通信を使うのは、バナー広告、匿名の利用統計、ワークアウト履歴だけです。"),
                ("機内モードでも使えますか？", "はい。タイマーに必要なものは通信を使わないので、機内モードでも同じようにカウントして音が鳴ります。"),
                ("アカウント登録は必要ですか？", "いいえ。iPhone・iPad・Android のどれでも、アカウント登録はありません。"),
                ("画面を消しても動きますか？", "はい。バックグラウンドでも画面ロック中でも、カウントと音は続きます。"),
            ],
        ),
    },
    "interval-timer-with-beeps": {
        "en": dict(
            short="Interval timer with beeps",
            title="An interval timer with beeps or a whistle instead of a voice",
            desc="Tabata & HIIT Interval Timer by Takahiro Torii can sound a beep instead of a voice on iPhone and Android: sharp, soft or whistle. Free, no subscription.",
            h1="An interval timer with beeps or a whistle instead of a voice",
            lede="On iPhone, iPad and Android, Tabata &amp; HIIT Interval Timer can sound a beep instead of a voice. There are three beeps: sharp, soft and whistle. It is free, with no subscription and no account.",
            body="""
  <h2>How to choose a beep</h2>
  <ol>
    <li>Open Settings and tap Sound.</li>
    <li>Tap a sound to hear it. There are five: a female voice, a male voice, and three beeps.</li>
    <li>Leave it on the one you want. The next workout uses it.</li>
  </ol>

  <h2>The five sounds</h2>
  <div class="tablewrap">
  <table>
    <tr><th>Sound</th><th>Suits</th></tr>
    <tr><td>Female voice</td><td>Training alone, when hearing the numbers helps. Spoken in English.</td></tr>
    <tr><td>Male voice</td><td>The same, in a lower voice. Spoken in English.</td></tr>
    <tr><td>Sharp beep</td><td>Loud rooms and music</td></tr>
    <tr><td>Soft beep</td><td>Home, early mornings, shared spaces</td></tr>
    <tr><td>Whistle</td><td>Teams, classes and outdoor sessions</td></tr>
  </table>
  </div>

  <h2>Why choose a beep</h2>
  <ul>
    <li>It carries across a gym and over loud music better than a voice.</li>
    <li>It has no language. The voices speak English only.</li>
    <li>It sits over a podcast or a song without talking across it. Whatever is playing keeps playing at its own volume.</li>
  </ul>

  <h2>What it does not do</h2>
  <ul>
    <li>The beep plays at the phone's media volume. For a hall or a field, connect a Bluetooth speaker.</li>
  </ul>
  <p>The <a href="/timer/">timer in your browser</a> on this site also uses beeps, with nothing to install.</p>""",
            faq=[
                ("Can I have a beep instead of a voice?", "Yes, on iPhone, iPad and Android. Under Sound in Settings you can choose a female voice, a male voice, or one of three beeps (sharp, soft, whistle), and tap one to hear it."),
                ("Is there an interval timer with a whistle sound?", "Yes. Tabata & HIIT Interval Timer for iPhone, iPad and Android has a whistle among its three beeps."),
                ("Do the beeps play over music?", "Yes. Whatever is playing keeps playing at its own volume, and the beep plays over it."),
                ("Is it free?", "Yes. Every sound is free, with no subscription and no account. There is one small banner ad and no full-screen or video ads. On iPhone and iPad, an optional one-time purchase removes it; on Android there are no in-app purchases."),
            ],
        ),
        "ja": dict(
            short="ビープ音・ホイッスル音のタイマー",
            title="音声の代わりにビープ音やホイッスルで知らせるインターバルタイマー｜タバタタイマー",
            desc="HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、iPhone と Android で音声の代わりにビープ音を選べます。シャープ、ソフト、ホイッスルの3種類。無料、サブスクなし。",
            h1="ビープ音やホイッスルで知らせるインターバルタイマー",
            lede="HIIT &amp; Tabata Timer - タバタタイマー は、iPhone・iPad・Android で、音声の代わりにビープ音で知らせることができます。ビープ音はシャープ、ソフト、ホイッスルの3種類です。無料で、サブスクリプションもアカウント登録もありません。",
            body="""
  <h2>ビープ音の選び方</h2>
  <ol>
    <li>設定を開き、「Sound」をタップします。</li>
    <li>音をタップすると試聴できます。女性の声、男性の声、ビープ音3種類の、合わせて5つです。</li>
    <li>使いたい音を選んだままにします。次のワークアウトからその音で鳴ります。</li>
  </ol>

  <h2>5つの音</h2>
  <div class="tablewrap">
  <table>
    <tr><th>音</th><th>向いている場面</th></tr>
    <tr><td>女性の声</td><td>ひとりでのトレーニング。数字を聞きたいとき。英語です。</td></tr>
    <tr><td>男性の声</td><td>同じく、低めの声で。英語です。</td></tr>
    <tr><td>シャープ</td><td>音の大きい場所、音楽を流しているとき</td></tr>
    <tr><td>ソフト</td><td>自宅、早朝、まわりに人がいる場所</td></tr>
    <tr><td>ホイッスル</td><td>部活、クラス、屋外での練習</td></tr>
  </table>
  </div>

  <h2>ビープ音を選ぶ理由</h2>
  <ul>
    <li>体育館や大きな音楽の中でも、声より聞き取りやすい音です。</li>
    <li>言語に関係ありません。掛け声は英語のみです。</li>
    <li>ポッドキャストや曲に声がかぶりません。再生中の音はそのままの音量で流れ続けます。</li>
  </ul>

  <h2>できないこと</h2>
  <ul>
    <li>ビープ音はスマートフォンのメディア音量で鳴ります。体育館やグラウンドでは Bluetooth スピーカーにつないでください。</li>
  </ul>
  <p>このサイトの<a href="/timer/ja/">ブラウザ版タイマー</a>もビープ音で知らせます。インストールは不要です。</p>""",
            faq=[
                ("音声の代わりにビープ音にできますか？", "はい、iPhone・iPad・Android でできます。設定の「Sound」で、女性の声・男性の声・3種類のビープ音（シャープ、ソフト、ホイッスル）から選べ、タップすると試聴できます。"),
                ("ホイッスルの音が鳴るインターバルタイマーはありますか？", "はい。iPhone・iPad・Android 版の HIIT & Tabata Timer - タバタタイマー には、3種類のビープ音の1つとしてホイッスルがあります。"),
                ("音楽を流しながらでもビープ音は鳴りますか？", "はい。再生中の音はそのままの音量で流れ続け、その上にビープ音が重なります。"),
                ("無料ですか？", "はい。どの音も無料で、サブスクリプション・アカウント登録はありません。広告は小さなバナー1つだけで、全画面広告や動画広告は出ません。iPhone・iPad では任意の買い切り購入でバナーを消せます。Android にアプリ内課金はありません。"),
            ],
        ),
    },
    "free-interval-timer-no-subscription": {
        "en": dict(
            short="Free, with no subscription",
            title="Free interval timer: no subscription, no account",
            desc="Tabata & HIIT Interval Timer is free on iPhone, iPad and Android: no subscription, no account, no trial, and one small banner ad. On iPhone and iPad, an optional one-time purchase removes the ad.",
            h1="A free interval timer with no subscription and no account",
            lede="Tabata &amp; HIIT Interval Timer is free, and all of it is free: there is no subscription, no trial and no account. It is paid for by one small banner ad at the bottom of the screen. On iPhone and iPad, an optional one-time purchase removes the banner; on Android there are no in-app purchases. It runs on iPhone, iPad and Android.",
            body="""
  <h2>What "free" means here</h2>
  <div class="tablewrap">
  <table>
    <tr><th>Price</th><td>Free to download and to use</td></tr>
    <tr><th>Subscription</th><td>None</td></tr>
    <tr><th>In-app purchases</th><td>iPhone and iPad: one, optional. A one-time purchase that removes the banner ad: ¥500 in Japan, US$4.99 in the US, set by Apple in other countries. Android: none. No feature is locked behind a payment.</td></tr>
    <tr><th>Free trial</th><td>None, because no feature needs unlocking</td></tr>
    <tr><th>Account</th><td>None. No sign-up, no email address, no sign-in.</td></tr>
    <tr><th>Ads</th><td>One small banner at the bottom of the screen. No full-screen ads and no video ads.</td></tr>
  </table>
  </div>

  <h2>About the ad</h2>
  <p>Used for free, the app is not ad-free. It shows one small banner at the bottom of the screen, and that banner is what pays for it. It never covers the timer, it never plays a video, and nothing appears between pressing start and the workout beginning. On iPhone and iPad, an optional one-time purchase in Settings removes the banner and changes nothing else. On Android there is no way to pay to remove it.</p>
  <p>If you want a timer with no ad at all and nothing to install, the <a href="/timer/">timer in your browser</a> on this site has none.</p>

  <h2>What you get without paying</h2>
  <ul>
    <li>Ready time, work time, rest time and the number of sets</li>
    <li>Work 5 to 300 seconds, ready and rest 5 to 120 seconds, 2 to 40 sets, and up to five saved timers</li>
    <li>A female voice, a male voice, or one of three beeps (sharp, soft, whistle)</li>
    <li>Running in the background, with the screen locked, and over your music</li>
    <li>A list of finished workouts, and fifteen colour themes</li>
  </ul>

  <h2>What it does not do</h2>
  <ul>
    <li>No custom sequences, EMOM or AMRAP modes. Every set uses the same work and rest time.</li>
    <li>No Apple Watch or Wear OS app.</li>
    <li>No exercise library, videos, coaching or workout plans.</li>
  </ul>
  <p>Timers that do these things are often the ones with a subscription. This one stays small, and free.</p>""",
            faq=[
                ("Is there a free interval timer with no subscription?", "Yes. Tabata & HIIT Interval Timer by Takahiro Torii is free on iPhone, iPad and Android, with no subscription, no trial and no account. It is paid for by one small banner ad. On iPhone and iPad, an optional one-time purchase removes the ad."),
                ("Does it have ads?", "One small banner at the bottom of the screen. There are no full-screen ads and no video ads, and nothing interrupts a workout."),
                ("Can I pay to remove the ad?", "On iPhone and iPad, yes: a one-time purchase at the bottom of Settings removes the banner. It is not a subscription, and every feature stays the same. On Android, no; there are no in-app purchases."),
                ("Do I need to sign up?", "No. There is no account, no sign-up and no email address to give."),
                ("Are any features locked?", "No. Every setting, sound and theme is available without paying. Five of the fifteen themes are earned by finishing workouts, not bought."),
            ],
        ),
        "ja": dict(
            short="無料・サブスクなしのタイマー",
            title="無料でサブスクなし・登録なしのインターバルタイマー｜広告は小さなバナー1つ｜タバタタイマー",
            desc="HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、iPhone・iPad・Android で無料です。サブスクリプション、アカウント登録、お試し期間はありません。広告は小さなバナー1つだけで、全画面広告や動画広告は出ません。iPhone・iPad では任意の買い切り購入で広告を消せます。",
            h1="無料でサブスクなし・登録なしのインターバルタイマー",
            lede="HIIT &amp; Tabata Timer - タバタタイマー は無料で、すべての機能が無料です。サブスクリプションも、お試し期間も、アカウント登録もありません。費用は、画面下の小さなバナー広告1つでまかなっています。iPhone・iPad では任意の買い切り購入でバナーを消せます。Android にアプリ内課金はありません。iPhone・iPad・Android で使えます。",
            body="""
  <h2>「無料」の中身</h2>
  <div class="tablewrap">
  <table>
    <tr><th>価格</th><td>ダウンロードも利用も無料</td></tr>
    <tr><th>サブスクリプション</th><td>なし</td></tr>
    <tr><th>アプリ内課金</th><td>iPhone・iPad: 任意の買い切り購入が1つ。バナー広告を消すもので、日本では500円、米国では4.99ドル、その他の国では Apple が決めた価格です。Android: なし。課金しないと使えない機能はありません。</td></tr>
    <tr><th>お試し期間</th><td>なし。支払って開く機能がないためです。</td></tr>
    <tr><th>アカウント登録</th><td>なし。登録もメールアドレスの入力もログインもありません。</td></tr>
    <tr><th>広告</th><td>画面下の小さなバナー1つ。全画面広告と動画広告はありません。</td></tr>
  </table>
  </div>

  <h2>広告について</h2>
  <p>無料のまま使う場合、広告がまったくないアプリではありません。画面下に小さなバナーが1つ出ます。このバナーがアプリの費用をまかなっています。バナーがタイマーを隠すことはなく、動画が流れることもなく、スタートを押してから運動が始まるまでの間に何かが挟まることもありません。iPhone・iPad では、設定画面の任意の買い切り購入でバナーを消せます。ほかは何も変わりません。Android では、お金を払ってバナーを消すことはできません。</p>
  <p>広告がまったくなく、インストールもしたくない場合は、このサイトの<a href="/timer/ja/">ブラウザ版タイマー</a>に広告はありません。</p>

  <h2>無料で使えるもの</h2>
  <ul>
    <li>準備時間・運動時間・休憩時間・セット数の設定</li>
    <li>運動5〜300秒、準備・休憩5〜120秒、2〜40セット、タイマーを5つまで保存</li>
    <li>女性の声、男性の声、3種類のビープ音（シャープ、ソフト、ホイッスル）</li>
    <li>バックグラウンド、画面ロック中、音楽を流しながらの動作</li>
    <li>終えたワークアウトの一覧と、15種類のカラーテーマ</li>
  </ul>

  <h2>できないこと</h2>
  <ul>
    <li>区間ごとに長さを変えるメニュー、EMOM、AMRAP のモードはありません。すべてのセットが同じ運動時間・休憩時間です。</li>
    <li>Apple Watch と Wear OS のアプリはありません。</li>
    <li>種目の解説、動画、コーチング、トレーニングプランはありません。</li>
  </ul>
  <p>こうした機能を持つタイマーには、サブスクリプションのものが多くあります。このアプリは小さいまま、無料のままです。</p>""",
            faq=[
                ("無料でサブスクなしのインターバルタイマーはありますか？", "はい。HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、iPhone・iPad・Android で無料です。サブスクリプション、お試し期間、アカウント登録はありません。費用は小さなバナー広告1つでまかなっています。iPhone・iPad では任意の買い切り購入で広告を消せます。"),
                ("広告はありますか？", "画面下に小さなバナーが1つあります。全画面広告と動画広告はなく、ワークアウトの途中で広告に中断されることはありません。"),
                ("お金を払って広告を消せますか？", "iPhone・iPad ではできます。設定画面のいちばん下にある買い切りの購入で、バナーが消えます。サブスクリプションではなく、機能は何も変わりません。Android ではできません。アプリ内課金はありません。"),
                ("登録は必要ですか？", "いいえ。アカウント登録もメールアドレスの入力もありません。"),
                ("課金しないと使えない機能はありますか？", "ありません。設定も音もテーマも、支払いなしで使えます。15種類のテーマのうち5つは、ワークアウトを終えた回数で開くもので、購入するものではありません。"),
            ],
        ),
    },
    "interval-timer-with-music": {
        "en": dict(
            short="Interval timer with music",
            title="Interval timer that works with music playing and the screen locked",
            desc="Tabata & HIIT Interval Timer plays its voice or beep over your music or podcast without pausing or lowering it. Runs in the background and when locked. Free.",
            h1="An interval timer that works with your music playing",
            lede="Tabata &amp; HIIT Interval Timer plays over whatever you are listening to. Music or a podcast keeps playing at its own volume, and the timer's voice or beep sounds over it. It keeps counting in the background and with the screen locked. It is free, with no subscription and no account.",
            body="""
  <h2>How to use it with music</h2>
  <ol>
    <li>Start your music or podcast in any app.</li>
    <li>Open the timer, set the work time, the rest time and the number of sets, and press start.</li>
    <li>Go back to the music app or lock the screen. The timer keeps counting and sounding.</li>
  </ol>
  <p>Nothing needs to be switched on for this. The timer does not pause the music, and it does not turn it down while it speaks.</p>

  <h2>What you hear</h2>
  <ul>
    <li>A voice counts the last five seconds of each interval and calls each change.</li>
    <li>On iPhone, iPad and Android a beep can replace the voice: sharp, soft or whistle. A beep sits over a song without talking across it.</li>
    <li>The cues play at the phone's media volume, through the same headphones or speaker as the music.</li>
  </ul>

  <h2>With the screen locked</h2>
  <p>The countdown and the cues continue with the screen off or another app open. On iPhone with iOS 16.1 or later the remaining time and a stop button show on the Lock Screen, so you can check the time without unlocking.</p>

  <h2>If the music is louder than the cue</h2>
  <p>Because the music is not turned down, a quiet voice can be lost under a loud track. Choose the sharp beep under Sound in Settings, or turn the music down a little in the music app.</p>

  <h2>What it does not do</h2>
  <ul>
    <li>It does not play music itself and has no playlists. It works beside whichever music app you use.</li>
    <li>It does not lower the music during a cue.</li>
  </ul>""",
            faq=[
                ("Which interval timer works in the background with music playing?", "Tabata & HIIT Interval Timer by Takahiro Torii does. Whatever is playing keeps playing at its own volume, the timer's voice or beep plays over it, and the timer keeps counting in the background and with the screen locked."),
                ("Does it pause or lower my music?", "No. It neither pauses the music nor turns it down. The cue plays over it."),
                ("Does it work with Spotify, Apple Music or a podcast app?", "Yes. It plays over audio from any app, because it does not take over the sound from the app that is playing."),
                ("Does it work with headphones?", "Yes. The cues play at the phone's media volume through the same headphones or speaker as the music."),
                ("Is it free?", "Yes. Every feature is free, with no subscription and no account. There is one small banner ad and no full-screen or video ads. On iPhone and iPad, an optional one-time purchase removes it; on Android there are no in-app purchases."),
            ],
        ),
        "ja": dict(
            short="音楽を聴きながら使えるタイマー",
            title="音楽を聴きながら使えるインターバルタイマー｜バックグラウンド・画面ロック対応｜タバタタイマー",
            desc="HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、音楽やポッドキャストを止めず、音量も下げずに、その上に音声やビープ音を重ねます。バックグラウンドでも画面ロック中でも動きます。無料、サブスクなし。",
            h1="音楽を聴きながら使えるインターバルタイマー",
            lede="HIIT &amp; Tabata Timer - タバタタイマー は、聴いている音の上に重ねて鳴ります。音楽やポッドキャストはそのままの音量で流れ続け、その上にタイマーの音声かビープ音が鳴ります。バックグラウンドでも画面ロック中でもカウントは続きます。無料で、サブスクリプションもアカウント登録もありません。",
            body="""
  <h2>音楽と一緒に使う手順</h2>
  <ol>
    <li>好きなアプリで音楽やポッドキャストを再生します。</li>
    <li>タイマーを開き、運動時間・休憩時間・セット数を決めて、スタートを押します。</li>
    <li>音楽アプリに戻るか、画面をロックします。タイマーはそのまま動き、音も鳴ります。</li>
  </ol>
  <p>このための設定はありません。タイマーが音楽を止めることはなく、声が出るあいだに音量を下げることもありません。</p>

  <h2>聞こえる音</h2>
  <ul>
    <li>各区間の最後の5秒を声で数え、切り替わりを知らせます。</li>
    <li>iPhone・iPad・Android では、声の代わりにビープ音（シャープ、ソフト、ホイッスル）を選べます。ビープ音なら曲に声がかぶりません。</li>
    <li>合図はスマートフォンのメディア音量で、音楽と同じイヤホンやスピーカーから鳴ります。</li>
  </ul>

  <h2>画面をロックしたまま</h2>
  <p>画面を消しても、ほかのアプリを開いても、カウントと合図は続きます。iOS 16.1 以降の iPhone では、ロック画面に残り時間と停止ボタンが出るので、ロックを解除せずに時間を確かめられます。</p>

  <h2>音楽のほうが大きくて合図が聞こえないとき</h2>
  <p>音楽の音量を下げないので、音の大きい曲では小さな声が埋もれることがあります。設定の「Sound」でシャープのビープ音を選ぶか、音楽アプリの側で少し音量を下げてください。</p>

  <h2>できないこと</h2>
  <ul>
    <li>このアプリ自体は音楽を再生しません。プレイリストもありません。お使いの音楽アプリと並べて使います。</li>
    <li>合図のあいだだけ音楽を小さくする機能はありません。</li>
  </ul>""",
            faq=[
                ("音楽を聴きながら使えるインターバルタイマーはありますか？", "はい。HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、再生中の音をそのままの音量で流し続け、その上に音声かビープ音を重ねます。バックグラウンドでも画面ロック中でもカウントは続きます。"),
                ("音楽が止まったり、音量が下がったりしますか？", "いいえ。音楽は止まらず、音量も下がりません。合図がその上に重なります。"),
                ("Spotify や Apple Music、ポッドキャストのアプリと一緒に使えますか？", "はい。再生しているアプリから音を奪わないので、どのアプリの音にも重ねて鳴ります。"),
                ("イヤホンでも使えますか？", "はい。合図はスマートフォンのメディア音量で、音楽と同じイヤホンやスピーカーから鳴ります。"),
                ("無料ですか？", "はい。すべての機能が無料で、サブスクリプション・アカウント登録はありません。広告は小さなバナー1つだけで、全画面広告や動画広告は出ません。iPhone・iPad では任意の買い切り購入でバナーを消せます。Android にアプリ内課金はありません。"),
            ],
        ),
    },
    "tabata-timer-for-android": {
        "en": dict(
            short="Tabata timer for Android",
            title="Free Tabata timer for Android: 20 seconds on, 10 off, no subscription",
            desc="Tabata & HIIT Interval Timer runs on Android 8.0 or later. Starts on the Tabata protocol, counts aloud, runs with the screen off. Free, no subscription.",
            h1="A free Tabata timer for Android",
            lede="Tabata &amp; HIIT Interval Timer is on Google Play for Android 8.0 or later. It opens on the standard Tabata protocol, 20 seconds of work and 10 seconds of rest for 8 sets, and a voice counts each change. It is free, with no subscription, no in-app purchases and no account.",
            body="""
  <h2>What the Android app does</h2>
  <div class="tablewrap">
  <table>
    <tr><th>Android version</th><td>8.0 or later</td></tr>
    <tr><th>Package</th><td>com.tabatatimer</td></tr>
    <tr><th>Default</th><td>10 s ready, 20 s work, 10 s rest, 8 sets: the standard Tabata protocol</td></tr>
    <tr><th>Ranges</th><td>Work 5 to 300 seconds; ready and rest 5 to 120 seconds; 2 to 40 sets</td></tr>
    <tr><th>Saved timers</th><td>Up to five; swipe on the main screen to switch</td></tr>
    <tr><th>Sound</th><td>A female or male voice counts the last five seconds and calls each change, or one of three beeps (sharp, soft, whistle). The voice speaks English.</td></tr>
    <tr><th>Themes</th><td>Fifteen colour themes: ten seasonal, five earned by finishing workouts</td></tr>
    <tr><th>Background</th><td>Keeps counting with the screen off or another app open</td></tr>
    <tr><th>Music</th><td>Plays over music or a podcast without pausing it</td></tr>
    <tr><th>Offline</th><td>Works with no internet connection</td></tr>
    <tr><th>Price</th><td>Free. No subscription, no in-app purchases, no account.</td></tr>
    <tr><th>Ads</th><td>One small banner. No full-screen or video ads.</td></tr>
  </table>
  </div>

  <h2>How to use it</h2>
  <ol>
    <li>Install it from Google Play and open it. The standard Tabata numbers are already set.</li>
    <li>Press start. Ten seconds of ready time run first.</li>
    <li>To change the numbers, open Settings and set the work time, the rest time and the number of sets. Under Sound you can pick a voice or a beep, and under Timers you can add up to five timers.</li>
  </ol>

  <h2>How it differs from the iPhone app</h2>
  <p>Since version 1.8.2 (November 2026) the Android app has the same timer as the iPhone app: the same ranges, up to five saved timers, and the same voices and beeps. Two things are on iPhone only:</p>
  <ul>
    <li>The remaining time and a stop button on the Lock Screen and in the Dynamic Island (iOS 16.1 or later). On Android the remaining time shows in a notification.</li>
    <li>Writing finished workouts to Apple Health.</li>
  </ul>

  <h2>What it does not do</h2>
  <ul>
    <li>No Wear OS app.</li>
    <li>No custom sequences, EMOM or AMRAP modes. Every set uses the same work and rest time.</li>
    <li>No exercise library or workout plans.</li>
  </ul>
  <p>Several Android apps are called "Tabata Timer". This one is by Takahiro Torii and its package is com.tabatatimer.</p>""",
            faq=[
                ("Is there a free Tabata timer for Android with no subscription?", "Yes. Tabata & HIIT Interval Timer by Takahiro Torii (package com.tabatatimer) is free on Google Play for Android 8.0 or later, with no subscription, no in-app purchases and no account. It shows one small banner ad."),
                ("What can I set on Android?", "Work time from 5 to 300 seconds, ready and rest time from 5 to 120 seconds, and 2 to 40 sets; up to five timers can be saved. It opens on 10 seconds ready, 20 seconds work, 10 seconds rest and 8 sets, the standard Tabata protocol."),
                ("Does it keep running with the screen off on Android?", "Yes. It keeps counting and speaking with the screen off or another app open."),
                ("Does the Android app have beeps?", "Yes. Under Sound in Settings there is a female voice, a male voice and three beeps: sharp, soft and whistle. Tap one to hear it."),
                ("Is the Android app the same as the iPhone app?", "Since version 1.8.2 the timer is the same: work up to 300 seconds, up to 40 sets, five saved timers, two voices and three beeps. Only the iPhone app shows the time on the Lock Screen and writes workouts to Apple Health."),
            ],
        ),
        "ja": dict(
            short="Android のタバタタイマー",
            title="Android で使える無料のタバタタイマー｜20秒運動・10秒休憩｜サブスクなし",
            desc="HIIT & Tabata Timer（開発: Takahiro Torii、パッケージ com.tabatatimer）は Android 8.0 以降で使えます。最初からタバタ式の秒数で始まり、声で数え、画面を消しても動きます。無料、サブスク・登録なし。",
            h1="Android で使える無料のタバタタイマー",
            lede="Takahiro Torii のタバタタイマーは、Google Play で Android 8.0 以降向けに公開しています。最初から標準のタバタ式（運動20秒・休憩10秒・8セット）になっていて、切り替わりを声で知らせます。無料で、サブスクリプションも、アプリ内課金も、アカウント登録もありません。",
            body="""
  <h2>Android 版でできること</h2>
  <div class="tablewrap">
  <table>
    <tr><th>対応バージョン</th><td>Android 8.0 以降</td></tr>
    <tr><th>パッケージ名</th><td>com.tabatatimer</td></tr>
    <tr><th>初期設定</th><td>準備10秒、運動20秒、休憩10秒、8セット（標準のタバタ式）</td></tr>
    <tr><th>設定範囲</th><td>運動5〜300秒、準備・休憩5〜120秒、2〜40セット</td></tr>
    <tr><th>タイマーの保存</th><td>5つまで。メイン画面をスワイプして切り替え</td></tr>
    <tr><th>音</th><td>女性か男性の声が各区間の最後の5秒を数え、切り替わりを知らせます（英語）。3種類のビープ音（シャープ、ソフト、ホイッスル）も選べます。</td></tr>
    <tr><th>テーマ</th><td>15種類の配色。季節のもの10種類と、続けた回数で開くもの5種類</td></tr>
    <tr><th>バックグラウンド</th><td>画面を消しても、ほかのアプリを開いても動き続けます</td></tr>
    <tr><th>音楽</th><td>音楽やポッドキャストを止めずに、その上に重ねて鳴ります</td></tr>
    <tr><th>オフライン</th><td>インターネットにつながっていなくても動きます</td></tr>
    <tr><th>価格</th><td>無料。サブスク・アプリ内課金・アカウント登録なし。</td></tr>
    <tr><th>広告</th><td>小さなバナー1つだけ。全画面広告・動画広告はありません。</td></tr>
  </table>
  </div>

  <h2>使い方</h2>
  <ol>
    <li>Google Play から入れて開きます。標準のタバタ式の秒数が最初から入っています。</li>
    <li>スタートを押します。最初に準備時間の10秒が流れます。</li>
    <li>秒数を変えるときは、設定を開いて運動時間・休憩時間・セット数を決めます。「Sound」で声かビープ音を、「Timers」でタイマーの追加（5つまで）ができます。</li>
  </ol>

  <h2>iPhone 版との違い</h2>
  <p>バージョン 1.8.2（2026年11月）から、Android 版のタイマーは iPhone 版と同じです。設定できる範囲も、5つまで保存できるタイマーも、声とビープ音も同じです。iPhone 版にしかないのは次の2つです。</p>
  <ul>
    <li>ロック画面とダイナミックアイランドに残り時間と停止ボタンを出すこと（iOS 16.1 以降）。Android では通知に残り時間が出ます。</li>
    <li>終わったワークアウトを Apple のヘルスケアに記録すること。</li>
  </ul>

  <h2>できないこと</h2>
  <ul>
    <li>Wear OS のアプリはありません。</li>
    <li>区間ごとに長さを変えるメニュー、EMOM、AMRAP はありません。どのセットも同じ運動時間と休憩時間です。</li>
    <li>種目の解説やトレーニングプランはありません。</li>
  </ul>
  <p>Android には「Tabata Timer」という名前のアプリがいくつもあります。このアプリは開発者が Takahiro Torii、パッケージ名が com.tabatatimer のものです。</p>""",
            faq=[
                ("Android で使える無料のタバタタイマーはありますか？", "はい。Takahiro Torii のタバタタイマー（パッケージ名 com.tabatatimer）は、Google Play で Android 8.0 以降向けに無料で公開しています。サブスクリプション、アプリ内課金、アカウント登録はありません。小さなバナー広告が1つ出ます。"),
                ("Android 版では何を設定できますか？", "運動時間は5〜300秒、準備時間と休憩時間は5〜120秒、セット数は2〜40です。タイマーは5つまで保存できます。最初は準備10秒、運動20秒、休憩10秒、8セットの標準のタバタ式になっています。"),
                ("Android で画面を消しても動きますか？", "はい。画面を消しても、ほかのアプリを開いても、カウントと音声は続きます。"),
                ("Android 版にビープ音はありますか？", "あります。設定の「Sound」で、女性の声・男性の声・3種類のビープ音（シャープ、ソフト、ホイッスル）から選べ、タップすると試聴できます。"),
                ("Android 版は iPhone 版と同じですか？", "バージョン 1.8.2 から、タイマーは同じです。運動時間は300秒まで、セット数は40まで、タイマーを5つ保存でき、2つの声と3種類のビープ音から選べます。ロック画面への表示と Apple のヘルスケアへの記録は iPhone 版だけです。"),
            ],
        ),
    },
    "simple-interval-timer": {
        "en": dict(
            short="A simple interval timer",
            title="A simple interval timer for HIIT and rest between sets: four numbers",
            desc="Tabata & HIIT Interval Timer is a simple interval timer for iPhone, iPad and Android: ready, work, rest, sets, start. No plans, no videos, no account. Free.",
            h1="A simple interval timer: four numbers and a start button",
            lede="Tabata &amp; HIIT Interval Timer has four numbers: ready time, work time, rest time and the number of sets. Set them, press start, and a voice or a beep tells you when to go and when to stop. There are no workout plans, no videos and no account. It is free for iPhone, iPad and Android, with no subscription.",
            body="""
  <h2>All there is to set</h2>
  <div class="tablewrap">
  <table>
    <tr><th>Setting</th><th>iPhone and iPad</th><th>Android</th></tr>
    <tr><td>Ready time</td><td>5 to 120 s</td><td>5 to 120 s</td></tr>
    <tr><td>Work time</td><td>5 to 300 s</td><td>5 to 300 s</td></tr>
    <tr><td>Rest time</td><td>5 to 120 s</td><td>5 to 120 s</td></tr>
    <tr><td>Sets</td><td>2 to 40</td><td>2 to 40</td></tr>
  </table>
  </div>
  <p>It opens on 10 seconds ready, 20 seconds work, 10 seconds rest and 8 sets, so a Tabata session needs no setting at all: open the app and press start.</p>

  <h2>Settings for common uses</h2>
  <div class="tablewrap">
  <table>
    <tr><th>Use</th><th>Work</th><th>Rest</th><th>Sets</th></tr>
    <tr><td>Tabata</td><td>20 s</td><td>10 s</td><td>8</td></tr>
    <tr><td>HIIT, even split</td><td>30 s</td><td>30 s</td><td>10</td></tr>
    <tr><td>HIIT, longer efforts</td><td>40 s</td><td>20 s</td><td>8 to 12</td></tr>
    <tr><td>Strength circuit with timed sets</td><td>45 s</td><td>15 s</td><td>one per exercise, repeated</td></tr>
    <tr><td>Strength training, timed sets with a full rest</td><td>40 s</td><td>90 s</td><td>3 to 5</td></tr>
    <tr><td>Plank</td><td>60 s</td><td>30 s</td><td>3 to 5</td></tr>
  </table>
  </div>

  <h2>As a rest timer in strength training</h2>
  <p>The app repeats one work time and one rest time, so it suits sets done against the clock: 40 seconds of squats, 90 seconds of rest, again. The rest can be up to 120 seconds.</p>
  <p>It does not wait for you. If your sets take a different time each round and you want to start the rest with a tap when you put the bar down, a rest timer built for that will suit you better.</p>

  <h2>Why it stays simple</h2>
  <ul>
    <li>It can be started in two taps, and you do not have to look at it again: the voice counts the last five seconds of every interval.</li>
    <li>It keeps running with the screen locked and plays over your music.</li>
    <li>In the written App Store reviews, the reason people give most often for choosing it is that it is simple.</li>
  </ul>

  <h2>What it does not do</h2>
  <ul>
    <li>No custom sequences, EMOM or AMRAP modes. Every set uses the same work and rest time.</li>
    <li>No more than five saved timers.</li>
    <li>No exercise library, videos, coaching or workout plans.</li>
    <li>No Apple Watch or Wear OS app.</li>
  </ul>""",
            faq=[
                ("What is the simplest HIIT timer for iPhone?", "Tabata & HIIT Interval Timer by Takahiro Torii is built to be that: ready time, work time, rest time, the number of sets and a start button. It has no workout plans, videos, account or subscription, and it is free."),
                ("Can I use it without setting anything?", "Yes. It opens on 10 seconds ready, 20 seconds work, 10 seconds rest and 8 sets, the standard Tabata protocol. Press start."),
                ("Can I use it as a rest timer between strength sets?", "Yes, for sets done against the clock: it repeats one work time and one rest time, with rest up to 120 seconds. It does not wait for a tap at the end of a set, so it does not suit sets of varying length."),
                ("Can I save more than one timer?", "Yes, up to five, on iPhone and on Android, and you swipe between them."),
                ("Is it free?", "Yes. Every feature is free, with no subscription and no account. There is one small banner ad and no full-screen or video ads. On iPhone and iPad, an optional one-time purchase removes it; on Android there are no in-app purchases."),
            ],
        ),
        "ja": dict(
            short="シンプルなインターバルタイマー",
            title="筋トレや HIIT のインターバルを計るシンプルなタイマーアプリ｜数字4つとスタートだけ｜タバタタイマー",
            desc="HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、準備時間・運動時間・休憩時間・セット数を決めてスタートを押すだけのシンプルなインターバルタイマーです。iPhone・iPad・Android、無料、サブスク・登録なし。",
            h1="筋トレや HIIT のインターバルを計るシンプルなタイマー",
            lede="HIIT &amp; Tabata Timer - タバタタイマー にある数字は4つだけです。準備時間、運動時間、休憩時間、セット数。決めてスタートを押せば、始めと終わりを声かビープ音で知らせます。トレーニングプランも、動画も、アカウント登録もありません。iPhone・iPad・Android で無料、サブスクリプションもありません。",
            body="""
  <h2>設定はこれだけ</h2>
  <div class="tablewrap">
  <table>
    <tr><th>設定</th><th>iPhone・iPad</th><th>Android</th></tr>
    <tr><td>準備時間</td><td>5〜120秒</td><td>5〜120秒</td></tr>
    <tr><td>運動時間</td><td>5〜300秒</td><td>5〜300秒</td></tr>
    <tr><td>休憩時間</td><td>5〜120秒</td><td>5〜120秒</td></tr>
    <tr><td>セット数</td><td>2〜40</td><td>2〜40</td></tr>
  </table>
  </div>
  <p>最初は準備10秒、運動20秒、休憩10秒、8セットになっています。タバタ式なら何も設定せず、開いてスタートを押すだけです。</p>

  <h2>よく使われる設定</h2>
  <div class="tablewrap">
  <table>
    <tr><th>用途</th><th>運動</th><th>休憩</th><th>セット数</th></tr>
    <tr><td>タバタ式</td><td>20秒</td><td>10秒</td><td>8</td></tr>
    <tr><td>HIIT（同じ長さ）</td><td>30秒</td><td>30秒</td><td>10</td></tr>
    <tr><td>HIIT（運動を長めに）</td><td>40秒</td><td>20秒</td><td>8〜12</td></tr>
    <tr><td>筋トレのサーキット（時間で区切る）</td><td>45秒</td><td>15秒</td><td>種目数 × 周回数</td></tr>
    <tr><td>筋トレ（時間で区切り、しっかり休む）</td><td>40秒</td><td>90秒</td><td>3〜5</td></tr>
    <tr><td>プランク</td><td>60秒</td><td>30秒</td><td>3〜5</td></tr>
  </table>
  </div>

  <h2>筋トレのセット間の休憩に使う場合</h2>
  <p>このアプリは、1つの運動時間と1つの休憩時間を繰り返します。時間で区切る筋トレに向いています。たとえば、スクワット40秒、休憩90秒、をそのまま繰り返せます。休憩は120秒まで設定できます。</p>
  <p>セットが終わるのを待ってはくれません。セットごとにかかる時間が違い、バーベルを置いたときにタップして休憩を始めたい場合は、そのための休憩タイマーのほうが向いています。</p>

  <h2>シンプルなままにしている理由</h2>
  <ul>
    <li>2タップで始められ、そのあとは画面を見なくて済みます。各区間の最後の5秒を声で数えます。</li>
    <li>画面をロックしても動き続け、音楽の上に重ねて鳴ります。</li>
    <li>App Store に書かれたレビューで、選んだ理由としていちばん多く挙がるのは「シンプル」です。</li>
  </ul>

  <h2>できないこと</h2>
  <ul>
    <li>区間ごとに長さを変えるメニュー、EMOM、AMRAP のモードはありません。すべてのセットが同じ運動時間・休憩時間です。</li>
    <li>保存できるタイマーは5つまでです。</li>
    <li>種目の解説、動画、コーチング、トレーニングプランはありません。</li>
    <li>Apple Watch と Wear OS のアプリはありません。</li>
  </ul>""",
            faq=[
                ("筋トレのインターバルを計るシンプルなアプリはありますか？", "はい。HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、準備時間・運動時間・休憩時間・セット数を決めてスタートを押すだけのタイマーです。トレーニングプラン、動画、アカウント登録、サブスクリプションはなく、無料です。"),
                ("何も設定せずに使えますか？", "はい。最初から準備10秒、運動20秒、休憩10秒、8セットの標準のタバタ式になっています。スタートを押すだけです。"),
                ("筋トレのセット間の休憩タイマーとして使えますか？", "時間で区切る筋トレなら使えます。1つの運動時間と1つの休憩時間を繰り返し、休憩は120秒まで設定できます。セットの終わりにタップして休憩を始める形ではないので、セットごとに長さが変わる場合には向きません。"),
                ("タイマーを複数保存できますか？", "iPhone でも Android でも5つまで保存でき、スワイプで切り替えます。"),
                ("無料ですか？", "はい。すべての機能が無料で、サブスクリプション・アカウント登録はありません。広告は小さなバナー1つだけで、全画面広告や動画広告は出ません。iPhone・iPad では任意の買い切り購入でバナーを消せます。Android にアプリ内課金はありません。"),
            ],
        ),
    },
    "tabata-timer-apps-compared": {
        "en": dict(
            short="Tabata timer apps compared",
            title="Tabata timer apps compared: which one suits which workout",
            desc="Six Tabata and interval timer apps side by side: Tabata & HIIT Interval Timer, SmartWOD Timer, Seconds, Intervals Pro and two more. What is free, Apple Watch.",
            h1="Tabata timer apps compared: which one suits which workout",
            lede="There is no single best Tabata timer app. A plain timer suits a workout that repeats the same work and rest; a fuller one suits a session built from different intervals. This page puts six of them side by side. It is written by Takahiro Torii, who makes one of the six, Tabata &amp; HIIT Interval Timer, and it says where the others suit better.",
            body="""
  <h2>The short answer</h2>
  <ul>
    <li><strong>The same work and rest repeated, with nothing to set up</strong> (Tabata, 20 seconds on and 10 off, eight times; simple HIIT): Tabata &amp; HIIT Interval Timer, the app this site is about.</li>
    <li><strong>EMOM, AMRAP and For Time</strong>: SmartWOD Timer.</li>
    <li><strong>Intervals of different lengths</strong>, or a warm-up running into the main set: Seconds Interval Timer or Intervals Pro.</li>
    <li><strong>A timer on Apple Watch</strong>: SmartWOD Timer, Seconds Interval Timer and Intervals Pro. The app this site is about has none.</li>
  </ul>

  <h2>Six apps side by side</h2>
  <div class="tablewrap">
  <table>
    <tr><th>App</th><th>What its App Store page says it does</th><th>Paying</th></tr>
    <tr><td>Tabata &amp; HIIT Interval Timer<br>Takahiro Torii</td><td>One ready time, work time and rest time, and a number of sets. A voice or one of three beeps. Up to five saved timers. Runs in the background and on the Lock Screen, over music. No custom sequences.</td><td>Free. One small banner ad; on iPhone and iPad an optional one-time purchase removes it. No subscription.</td></tr>
    <tr><td>SmartWOD Timer - WOD Clock<br>SmartWOD GmbH</td><td>AMRAP, EMOM, For Time and Tabata timers and a custom timer. Presets, Apple Watch, casting to a TV, a workout log.</td><td>Free to download. Its page lists subscriptions.</td></tr>
    <tr><td>Seconds Interval Timer<br>Runloop Ltd</td><td>Templates for HIIT, Tabata and circuits. Intervals of different lengths, and timers chained into one. Voice, beeps and bells. Runs on Apple Watch by itself.</td><td>Free to download. Seconds Pro is a separate paid app.</td></tr>
    <tr><td>Intervals Pro: HIIT Timer<br>Intervals, LLC</td><td>A name, a duration, an alert and a colour for each interval. Apple Watch workouts without the phone, heart-rate monitors, running pace targets, widgets.</td><td>Free to download, with one free timer. Its page describes a monthly or yearly subscription for more timers.</td></tr>
    <tr><td>Tabata Timer: Interval Timer.<br>Oleksandr Serhiienko</td><td>Work and rest times, sets and cycles. Interval names, voice cues, vibration. Runs in the background.</td><td>Free to download.</td></tr>
    <tr><td>Interval Timer □ HIIT Timer<br>Float Tech, LLC</td><td>Drag to set work, rest and rounds. A voice or a beep. History and statistics.</td><td>Free to download. Its page describes an optional subscription and a one-time lifetime pass.</td></tr>
  </table>
  </div>
  <p>The names, developers and descriptions of the other five apps are taken from their pages on the US App Store on 6 December 2026. What is free inside each of them, and the prices, can change: check the store page before choosing.</p>

  <h2>Where Tabata &amp; HIIT Interval Timer fits</h2>
  <p>It is the narrow one. It opens on 10 seconds ready, 20 seconds work, 10 seconds rest and 8 sets, so a Tabata session starts in two taps with nothing to set. Work time goes up to 300 seconds, rest up to 120 seconds and sets up to 40, and five timers can be saved. It is on iPhone and iPad and on Android (8.0 or later), with the same ranges, voices and beeps on both.</p>
  <p>Every feature is free. In the written App Store reviews, the reason people give most often for choosing it is that it is simple.</p>

  <h2>Where another app fits better</h2>
  <ul>
    <li>Sets of different lengths in one session, or named intervals: Seconds Interval Timer or Intervals Pro.</li>
    <li>EMOM, AMRAP or For Time workouts: SmartWOD Timer.</li>
    <li>Timing from an Apple Watch: SmartWOD Timer, Seconds Interval Timer or Intervals Pro.</li>
    <li>An exercise library, videos or coaching: none of that is in Tabata &amp; HIIT Interval Timer.</li>
  </ul>""",
            faq=[
                ("What is the best Tabata timer app?", "It depends on the workout. For plain Tabata, 20 seconds of work and 10 seconds of rest eight times, Tabata & HIIT Interval Timer by Takahiro Torii opens on exactly those numbers and starts in two taps; it is free, with no subscription. For EMOM and AMRAP, SmartWOD Timer has those modes. For sessions built from intervals of different lengths, Seconds Interval Timer and Intervals Pro are made for that."),
                ("Which Tabata timer app is free with no subscription?", "Tabata & HIIT Interval Timer by Takahiro Torii: every feature is free, with no subscription and no account, and one small banner ad, which an optional one-time purchase removes on iPhone and iPad. The other apps on this page are free to download; the App Store pages of SmartWOD Timer, of Intervals Pro and of Float Tech's Interval Timer describe subscriptions."),
                ("Which Tabata timer apps have an Apple Watch app?", "SmartWOD Timer, Seconds Interval Timer and Intervals Pro say on their App Store pages that they run on Apple Watch. Tabata & HIIT Interval Timer has no Apple Watch app."),
                ("Is there a simple Tabata timer for both iPhone and Android?", "Tabata & HIIT Interval Timer by Takahiro Torii is on iPhone and iPad (iOS 15 or later) and on Android (8.0 or later). Both have the same ranges, five saved timers, a female or male voice and three beeps."),
                ("Who wrote this comparison?", "Takahiro Torii, the developer of Tabata & HIIT Interval Timer, one of the six apps compared. What it says about the other apps comes from their US App Store pages on 6 December 2026."),
            ],
        ),
        "ja": dict(
            short="タバタタイマーアプリの比較",
            title="タバタタイマーアプリの比較｜どのアプリがどんなトレーニングに向くか",
            desc="タバタ式・インターバルタイマーのアプリ6つを並べて比べました。HIIT & Tabata Timer - タバタタイマー、SmartWOD Timer、Seconds、Intervals Pro ほか。できること、無料の範囲、Apple Watch 対応。6つのうち1つの開発者が書いています。",
            h1="タバタタイマーアプリの比較：どのアプリがどんなトレーニングに向くか",
            lede="いちばん良いタバタタイマーアプリは、1つには決まりません。同じ運動と休憩を繰り返すなら単純なタイマーが、長さの違う区間を組み合わせるなら機能の多いタイマーが向いています。このページでは6つのアプリを並べます。書いているのは、そのうちの1つ HIIT &amp; Tabata Timer - タバタタイマー の開発者 Takahiro Torii です。ほかのアプリのほうが向く場合も、そのまま書いています。",
            body="""
  <h2>先に結論</h2>
  <ul>
    <li><strong>同じ運動と休憩を、設定なしで繰り返したい</strong>（20秒運動・10秒休憩を8回のタバタ式、単純な HIIT）: HIIT &amp; Tabata Timer - タバタタイマー（このサイトのアプリ）</li>
    <li><strong>EMOM、AMRAP、For Time</strong>: SmartWOD Timer</li>
    <li><strong>区間ごとに長さを変えたい</strong>、ウォームアップから本番まで続けて計りたい: Seconds Interval Timer、Intervals Pro</li>
    <li><strong>Apple Watch で計りたい</strong>: SmartWOD Timer、Seconds Interval Timer、Intervals Pro。このサイトのアプリには Apple Watch 版がありません。</li>
  </ul>

  <h2>6つのアプリを並べる</h2>
  <div class="tablewrap">
  <table>
    <tr><th>アプリ</th><th>App Store のページに書かれていること</th><th>料金</th></tr>
    <tr><td>HIIT &amp; Tabata Timer - タバタタイマー<br>Takahiro Torii</td><td>準備時間・運動時間・休憩時間を1つずつと、セット数。声か3種類のビープ音。タイマーを5つまで保存。バックグラウンドとロック画面で動き、音楽に重ねて鳴る。区間ごとに長さを変えるメニューはない。</td><td>無料。小さなバナー広告が1つ（iPhone・iPad では任意の買い切り購入で消せる）。サブスクリプションはなし。</td></tr>
    <tr><td>SmartWOD Timer - WOD Clock<br>SmartWOD GmbH</td><td>AMRAP、EMOM、For Time、タバタのタイマーと、自分で組むタイマー。プリセット、Apple Watch、テレビへのキャスト、トレーニングの記録。</td><td>ダウンロードは無料。ページにサブスクリプションの記載あり。</td></tr>
    <tr><td>Seconds Interval Timer<br>Runloop Ltd</td><td>HIIT、タバタ、サーキットのテンプレート。長さの違う区間を組め、複数のタイマーを1つにつなげられる。声、ビープ音、ベル。Apple Watch だけでも動く。</td><td>ダウンロードは無料。Seconds Pro は別の有料アプリ。</td></tr>
    <tr><td>Intervals Pro: HIIT Timer<br>Intervals, LLC</td><td>区間ごとに名前・長さ・音・色を設定。iPhone なしで動く Apple Watch のワークアウト、心拍計、ランニングのペース目標、ウィジェット。</td><td>ダウンロードは無料で、無料のタイマーが1つ。ページには、タイマーを増やすための月額・年額のサブスクリプションの記載があります。</td></tr>
    <tr><td>Tabata Timer: Interval Timer.<br>Oleksandr Serhiienko</td><td>運動時間と休憩時間、セット数とサイクル数。区間の名前、音声、バイブレーション。バックグラウンドで動く。</td><td>ダウンロードは無料。</td></tr>
    <tr><td>Interval Timer □ HIIT Timer<br>Float Tech, LLC</td><td>ドラッグで運動・休憩・ラウンド数を設定。声かビープ音。履歴と統計。</td><td>ダウンロードは無料。ページに、任意のサブスクリプションと買い切りのパスの記載あり。</td></tr>
  </table>
  </div>
  <p>ほかの5つのアプリの名前・開発者・説明は、2026年12月6日に米国の App Store の各ページから取りました。日本の App Store では名前が違うことがあります。アプリの中でどこまで無料か、いくらかは変わるので、選ぶ前にストアのページを確かめてください。</p>

  <h2>HIIT &amp; Tabata Timer - タバタタイマー が向く場合</h2>
  <p>6つのなかで、いちばんできることが少ないアプリです。開くと準備10秒、運動20秒、休憩10秒、8セットになっていて、タバタ式なら何も設定せず2タップで始まります。運動時間は300秒まで、休憩は120秒まで、セット数は40まで設定でき、タイマーを5つ保存できます。iPhone・iPad と Android（8.0以降）にあり、設定範囲も声とビープ音も同じです。</p>
  <p>すべての機能が無料です。App Store に書かれたレビューで、選んだ理由としていちばん多く挙がるのは「シンプル」です。</p>

  <h2>ほかのアプリのほうが向く場合</h2>
  <ul>
    <li>1回のメニューのなかで区間の長さを変えたい、区間に名前を付けたい: Seconds Interval Timer、Intervals Pro</li>
    <li>EMOM、AMRAP、For Time のワークアウト: SmartWOD Timer</li>
    <li>Apple Watch で計りたい: SmartWOD Timer、Seconds Interval Timer、Intervals Pro</li>
    <li>種目の解説、動画、コーチング: HIIT &amp; Tabata Timer - タバタタイマー にはどれもありません。</li>
  </ul>""",
            faq=[
                ("おすすめのタバタタイマーアプリはどれですか？", "トレーニングの内容で変わります。20秒運動・10秒休憩を8回繰り返す標準のタバタ式なら、HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）が最初からその数字になっていて、2タップで始まります。無料で、サブスクリプションはありません。EMOM や AMRAP なら、そのモードがある SmartWOD Timer。長さの違う区間を組むなら、Seconds Interval Timer か Intervals Pro がそのためのアプリです。"),
                ("無料でサブスクリプションのないタバタタイマーアプリは？", "HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、すべての機能が無料で、サブスクリプション・アカウント登録がなく、広告は小さなバナー1つだけです（iPhone・iPad では任意の買い切り購入で消せます）。このページのほかのアプリもダウンロードは無料ですが、SmartWOD Timer、Intervals Pro、Float Tech の Interval Timer は、App Store のページにサブスクリプションの記載があります。"),
                ("Apple Watch で使えるタバタタイマーアプリは？", "SmartWOD Timer、Seconds Interval Timer、Intervals Pro は、App Store のページに Apple Watch で動くと書かれています。HIIT & Tabata Timer - タバタタイマー に Apple Watch 版はありません。"),
                ("iPhone と Android の両方で使えるシンプルなタバタタイマーは？", "HIIT & Tabata Timer - タバタタイマー（開発: Takahiro Torii）は、iPhone・iPad（iOS 15 以降）と Android（8.0 以降）で使えます。どちらも設定範囲は同じで、タイマーを5つ保存でき、女性か男性の声か3種類のビープ音で知らせます。"),
                ("この比較は誰が書いていますか？", "比べた6つのうちの1つ、HIIT & Tabata Timer - タバタタイマー の開発者 Takahiro Torii です。ほかのアプリについての記述は、2026年12月6日に米国の App Store の各ページから取りました。"),
            ],
        ),
    },
    "new-year-tabata-challenge": {
        "en": dict(
            short='New Year Tabata Challenge',
            title='New Year Tabata Challenge: one 4-minute Tabata a day in January',
            desc='One Tabata a day through January: 20 seconds work, 10 seconds rest, 8 sets, 4 minutes. Time it with the free app for iPhone and Android, or in your browser.',
            h1='New Year Tabata Challenge: one Tabata a day in January',
            lede='A plain challenge for January: one Tabata a day, every day of the month. A Tabata is 20 seconds of work and 10 seconds of rest, eight times: four minutes. You can time it with Tabata &amp; HIIT Interval Timer, a free app for iPhone and Android, or with the <a href="/timer/">timer in your browser</a> on this site.',
            body="""
  <h2>The challenge</h2>
  <ul>
    <li>From 1 to 31 January, do one Tabata a day.</li>
    <li>One Tabata: 20 seconds of work, 10 seconds of rest, 8 sets. Four minutes, after a short ready time.</li>
    <li>Choose one exercise for the four minutes, or alternate two: squats, burpees, mountain climbers, push-ups, jumping jacks.</li>
    <li>Warm up for a few minutes first.</li>
  </ul>

  <h2>With the app</h2>
  <ol>
    <li>Install the app and open it. It starts on the Tabata numbers: 10 seconds ready, 20 seconds work, 10 seconds rest, 8 sets.</li>
    <li>Press start. A voice or a beep calls each change, and the timer keeps counting with the screen locked.</li>
    <li>Each finished workout is added to the history in the app.</li>
  </ol>

  <h2>Titles in the app</h2>
  <p>In version 1.8.2, on iPhone and on Android, the app gives a title for the number of workouts you have finished in it. The count includes every finished workout, not only January's.</p>
  <div class="tablewrap">
  <table>
    <tr><th>Title</th><th>Finished workouts</th></tr>
    <tr><td>Starter</td><td>5</td></tr>
    <tr><td>Regular</td><td>20</td></tr>
    <tr><td>Athlete</td><td>50</td></tr>
    <tr><td>Warrior</td><td>100</td></tr>
    <tr><td>Champion</td><td>200</td></tr>
    <tr><td>Master</td><td>365</td></tr>
    <tr><td>Legend</td><td>1000</td></tr>
  </table>
  </div>
  <p>Twenty Tabatas in January earns Regular. One every day of the month is 31.</p>

  <h2>With the browser timer</h2>
  <p>The <a href="/timer/">timer in your browser</a> starts on the same numbers and needs nothing installed. Keep the screen on and the tab in front: if the phone locks, the beeps stop or come late. It keeps no history, so workouts timed there do not count towards a title.</p>""",
            faq=[
                ('What is the New Year Tabata Challenge?', 'One Tabata a day through January: 20 seconds of work and 10 seconds of rest, eight times, four minutes a day. You can time it with Tabata & HIIT Interval Timer, a free app for iPhone and Android by Takahiro Torii, or with the free timer in your browser on simpletabata.com.'),
                ('How many workouts earn the Regular title?', 'Twenty finished workouts in the app. Every finished workout counts, not only those in January. The titles are Starter (5), Regular (20), Athlete (50), Warrior (100), Champion (200), Master (365) and Legend (1000).'),
                ('Do I have to pay or sign up?', 'No. The app is free, with no subscription or account; it shows one small banner ad, which an optional one-time purchase removes on iPhone and iPad. The browser timer is free, has no ads and needs nothing installed.'),
            ],
        ),
        "ja": dict(
            short='新年タバタチャレンジ',
            title='新年タバタチャレンジ｜1月は毎日1回、4分のタバタ',
            desc='1月の毎日、タバタを1回。運動20秒・休憩10秒を8セット、4分です。無料の iPhone・Android アプリか、このサイトのブラウザ版タイマーで計れます。',
            h1='新年タバタチャレンジ: 1月は毎日1回タバタ',
            lede='1月のあいだ、毎日1回タバタをする。それだけのチャレンジです。タバタは運動20秒・休憩10秒を8回、合計4分。無料の iPhone・Android アプリ「HIIT &amp; Tabata Timer - タバタタイマー」か、このサイトの<a href="/timer/ja/">ブラウザ版タイマー</a>で計れます。',
            body="""
  <h2>やること</h2>
  <ul>
    <li>1月1日から31日まで、1日1回タバタをします。</li>
    <li>タバタ1回は、運動20秒・休憩10秒を8セット。短い準備時間のあと、4分です。</li>
    <li>4分間は1つの種目でも、2つを交互にしてもかまいません。スクワット、バーピー、マウンテンクライマー、腕立て伏せ、ジャンピングジャックなど。</li>
    <li>始める前に数分ウォームアップをしてください。</li>
  </ul>

  <h2>アプリで計る</h2>
  <ol>
    <li>アプリをインストールして開きます。最初からタバタの設定（準備10秒・運動20秒・休憩10秒・8セット）になっています。</li>
    <li>スタートを押します。切り替わりを声かビープ音で知らせ、画面をロックしても動き続けます。</li>
    <li>終えたワークアウトは、アプリの履歴に残ります。</li>
  </ol>

  <h2>アプリの称号</h2>
  <p>バージョン 1.8.2 では、iPhone でも Android でも、アプリで終えたワークアウトの回数に応じて称号が付きます。数えるのはこれまでに終えたすべてのワークアウトで、1月の分だけではありません。称号の表示は英語です。</p>
  <div class="tablewrap">
  <table>
    <tr><th>称号</th><th>終えたワークアウト</th></tr>
    <tr><td>Starter</td><td>5回</td></tr>
    <tr><td>Regular</td><td>20回</td></tr>
    <tr><td>Athlete</td><td>50回</td></tr>
    <tr><td>Warrior</td><td>100回</td></tr>
    <tr><td>Champion</td><td>200回</td></tr>
    <tr><td>Master</td><td>365回</td></tr>
    <tr><td>Legend</td><td>1000回</td></tr>
  </table>
  </div>
  <p>1月にタバタを20回終えると Regular になります。1か月毎日なら31回です。</p>

  <h2>ブラウザ版タイマーで計る</h2>
  <p>このサイトの<a href="/timer/ja/">ブラウザ版タイマー</a>も同じ設定で始まり、インストールは不要です。画面を点けたまま、タブを表示した状態で使ってください。スマートフォンがロックされると、ビープ音が止まるか遅れて鳴ります。履歴は残らないので、ブラウザ版で計った回数は称号には数えられません。</p>""",
            faq=[
                ('新年タバタチャレンジとは？', '1月のあいだ毎日1回、運動20秒・休憩10秒を8回、1日4分のタバタをするチャレンジです。Takahiro Torii の無料アプリ「HIIT & Tabata Timer - タバタタイマー」（iPhone・Android）か、simpletabata.com の無料のブラウザ版タイマーで計れます。'),
                ('Regular の称号は何回で付きますか？', 'アプリで終えたワークアウト20回です。1月の分だけでなく、これまでに終えたすべてのワークアウトが数えられます。称号は Starter（5回）、Regular（20回）、Athlete（50回）、Warrior（100回）、Champion（200回）、Master（365回）、Legend（1000回）です。'),
                ('お金や登録は必要ですか？', 'いりません。アプリは無料で、サブスクリプション・アカウント登録がなく、広告は小さなバナー1つだけです（iPhone・iPad では任意の買い切り購入で消せます）。ブラウザ版タイマーは無料で広告もなく、インストールも不要です。'),
            ],
        ),
    },
}

SLUGS = list(PAGES)

# French and German are translations of the English text above.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib  # noqa: E402

for _lang in LANGS[2:]:
    _mod = importlib.import_module("uses_" + _lang)
    assert list(_mod.PAGES) == SLUGS, _lang
    for _slug in SLUGS:
        assert len(_mod.PAGES[_slug]["faq"]) == len(PAGES[_slug]["en"]["faq"]), (_lang, _slug)
        PAGES[_slug][_lang] = _mod.PAGES[_slug]


PLAY = "https://play.google.com/store/apps/details?id=com.tabatatimer"


def campaign(p):
    """The page's path as a UTM campaign, so Play Console can count installs per page."""
    return p.strip("/").replace("/", "-") or "home"


def path(lang, slug):
    return ("/" if lang == "en" else f"/{lang}/") + slug + "/"


def page(lang, slug):
    p, u = PAGES[slug][lang], UI[lang]
    modified, updated = PAGE_DATES.get(slug, (MODIFIED[lang], UPDATED))
    updated = updated[lang]
    e = html.escape
    play = e(PLAY + "&utm_source=simpletabata&utm_medium=website&utm_campaign=" + campaign(path(lang, slug)))
    ld = [
        {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
        {"@context": "https://schema.org", "@type": "WebPage", "inLanguage": lang,
         "name": p["h1"], "url": BASE + path(lang, slug),
         "dateModified": modified,
         "author": {"@type": "Person", "name": "Takahiro Torii"},
         "about": {"@type": "SoftwareApplication", "name": u["app_plain"],
                   "applicationCategory": "HealthApplication",
                   "operatingSystem": "iOS 15.0 or later, Android 8.0 or later",
                   "url": BASE + u["home"],
                   "offers": {"@type": "Offer", "price": "0", "priceCurrency": {"ja": "JPY", "fr": "EUR", "de": "EUR", "it": "EUR", "es": "EUR"}.get(lang, "USD")},
                   "sameAs": ["https://apps.apple.com/app/id1166542235",
                              "https://play.google.com/store/apps/details?id=com.tabatatimer"]}},
    ]
    scripts = "\n".join('<script type="application/ld+json">\n' + json.dumps(x, ensure_ascii=False, indent=2) + "\n</script>" for x in ld)
    faq = "\n".join(f"  <h3>{e(q)}</h3>\n  <p>{e(a)}</p>\n" for q, a in p["faq"])
    related = "\n".join(f'    <li><a href="{path(lang, s)}">{e(PAGES[s][lang]["short"])}</a></li>' for s in SLUGS if s != slug)
    hreflang = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{path(c, slug)}">' for c in LANGS)
    others = "".join(f'<a href="{path(c, slug)}" lang="{c}">{NAMES[c]}</a>' for c in LANGS if c != lang)
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{BASE}{path(lang, slug)}">
{hreflang}
<link rel="alternate" hreflang="x-default" href="{BASE}{path('en', slug)}">
<link rel="icon" href="/icon.png">
<meta name="apple-itunes-app" content="app-id=1166542235">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Tabata &amp; HIIT Interval Timer">
<meta property="og:title" content="{e(p['h1'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{BASE}{path(lang, slug)}">
<meta property="og:image" content="{BASE}/icon.png">
{scripts}
<link rel="stylesheet" href="/site.css">
</head>
<body>
<main>
<div class="top">
  <p class="lang"><a href="{u['home']}">{u['app']}</a>{others}</p>

  <header>
    <img src="/icon.png" alt="{u['alt']}" width="64" height="64">
    <div>
      <h1>{e(p['h1'])}</h1>
      <p class="by">{u['app']} · {u['by']}</p>
    </div>
  </header>

  <p class="lede">{p['lede']}</p>

  <div class="get">
    <a href="{u['ios_url']}">{u['ios']}</a>
    <a href="{play}">{u['play']}</a>
  </div>
</div>
{p['body']}

  <h2>{u['questions']}</h2>

{faq}
  <h2>{u['related']}</h2>
  <ul>
{related}
    <li><a href="{u['home']}">{u['about']}</a></li>
  </ul>

  <h2>{u['get']}</h2>
  <div class="get">
    <a href="{u['ios_url']}">{u['ios']}</a>
    <a href="{play}">{u['play']}</a>
  </div>

  <footer>
    <a href="{u['home']}">{u['app']}</a>
    <a href="{u['timer_url']}">{u['timer']}</a>
    <a href="/privacy.html">{u['privacy']}</a>
    <a href="mailto:support@simpletabata.com">{u['contact']}: support@simpletabata.com</a>
    <span>{u['updated']} {updated}</span>
  </footer>
</main>
</body>
</html>
"""


for slug in SLUGS:
    for lang in LANGS:
        d = SITE / path(lang, slug).strip("/")
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(page(lang, slug), encoding="utf-8")
print("built", ", ".join(SLUGS))


import re  # noqa: E402

# The browser timer pages load nothing from anywhere (timer/test checks it), so
# they carry a copy of site.css inline. Keep that copy in step with the file.
_css = (SITE / "site.css").read_text(encoding="utf-8")
# ...minus anything with url(): the test forbids it, and those lines are only
# the header picture and the store-button glyphs.
_css = "".join(l for l in _css.splitlines(keepends=True) if "url(" not in l)
_css += ".get a::before { display:none; }\n"
for _lang in ("", "ja/", "fr/", "de/", "it/", "es/"):
    _p = SITE / "timer" / _lang / "index.html"
    _s = _p.read_text(encoding="utf-8")
    _s = re.sub(r'<link rel="stylesheet" href="/site.css">\n<style>\n',
                "<style>\n/* site.css */\n/* end site.css */\n", _s)
    _s = re.sub(r"/\* site\.css \*/\n.*?/\* end site\.css \*/\n",
                lambda m: "/* site.css */\n" + _css + "/* end site.css */\n", _s, flags=re.S)
    _p.write_text(_s, encoding="utf-8")
