import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
st.write("最初の一歩")
import streamlit as st
import random

st.set_page_config(page_title="セキュリティ防衛＆用語図鑑", page_icon="🛡️")

st.title("🛡️ ファイアウォール・ディフェンダー")
st.write("通信ログを見て【許可】か【遮断】を判断し、サイバーセキュリティ用語をマスターしよう！")

# 通信データと用語解説のマスターデータ
TRAFFIC_DATA = [
    {
        "id": "normal_get",
        "req": "GET /index.html HTTP/1.1",
        "ip": "192.168.1.10",
        "is_attack": False,
        "term": "HTTP GETリクエスト（正常）",
        "desc": "Webページや画像などのデータをサーバから取得するための最も基本的な正常通信です。",
        "defense": "正常な通信のため、遮断せずに許可します。"
    },
    {
        "id": "sqli",
        "req": "GET /login?user=admin' OR '1'='1",
        "ip": "203.0.113.45",
        "is_attack": True,
        "term": "SQLインジェクション",
        "desc": "入力欄に不正なSQL文（データベース命令）を紛れ込ませ、パスワード認証を突破したり個人情報を盗み出したりする攻撃です。",
        "defense": "対策：プレースホルダ（バインド機構）を使って、入力値を命令文として解釈させないようにします。"
    },
    {
        "id": "xss",
        "req": "GET /search?q=<script>alert('hack')</script>",
        "ip": "185.220.101.5",
        "is_attack": True,
        "term": "XSS（クロスサイトスクリプティング）",
        "desc": "Webサイトの入力欄に悪意のあるJavaScriptを埋め込み、他の利用者のブラウザ上で勝手に実行させてCookie（ログイン情報）などを盗む攻撃です。",
        "defense": "対策：HTMLの特殊文字（< や > など）を無害な文字に変換する「サニタイジング（エスケープ処理）」を行います。"
    },
    {
        "id": "dir_trav",
        "req": "GET /download?file=../../../../etc/passwd",
        "ip": "45.33.22.11",
        "is_attack": True,
        "term": "ディレクトリトラバーサル",
        "desc": "「../」などの文字列を使って公開フォルダの上の階層へ移動し、サーバ内の設定ファイルやパスワードファイルを不正に閲覧する攻撃です。",
        "defense": "対策：外部からの入力でファイル名を直接指定させない、またはパスに含まれる「../」を無効化します。"
    },
    {
        "id": "bruteforce",
        "req": "POST /admin/login (1秒間に500回のログイン連続試行)",
        "ip": "91.121.88.200",
        "is_attack": True,
        "term": "ブルートフォース攻撃（総当たり攻撃）",
        "desc": "考えられるすべてのパスワードの組み合わせをプログラムで高速に試し続け、不正ログインを狙う攻撃です。",
        "defense": "対策：ログイン失敗回数に制限（アカウントロック）を設ける、多要素認証（MFA）を導入します。"
    },
    {
        "id": "ddos",
        "req": "GET / HTTP/1.1 (世界中の10万台のIPから同時大量アクセス)",
        "ip": "Multiple IPs (Botnet)",
        "is_attack": True,
        "term": "DDoS攻撃（分散型サービス妨害攻撃）",
        "desc": "ウイルスに感染させた多数のパソコン（ボットネット）から一斉に大量のデータを送りつけ、サーバをパンクさせてサービスを停止させる攻撃です。",
        "defense": "対策：CDNやWAF（Webアプリケーションファイアウォール）を導入し、異常なトラフィックを遮断します。"
    },
    {
        "id": "os_cmd",
        "req": "POST /ping?host=8.8.8.8; rm -rf /",
        "ip": "104.244.42.1",
        "is_attack": True,
        "term": "OSコマンドインジェクション",
        "desc": "Webアプリへの入力値にOSのコマンド（ファイル削除や乗っ取り命令など）を混ぜ込み、サーバのOS上で不正に実行させる攻撃です。",
        "defense": "対策：WebアプリからOSのシェルを直接呼び出さない設計にします。"
    },
    {
        "id": "normal_api",
        "req": "GET /api/v1/weather?city=Kumamoto",
        "ip": "133.95.10.1",
        "is_attack": False,
        "term": "REST APIリクエスト（正常）",
        "desc": "外部サービスやアプリ同士がJSON形式などでデータをやり取りするための正常な通信です。",
        "defense": "正常な通信のため許可します。"
    }
]

# セッション状態の初期化（個別チェック版）
if "score" not in st.session_state:
    st.session_state.score = 0
if "hp" not in st.session_state:
    st.session_state.hp = 3
if "unlocked" not in st.session_state:
    st.session_state.unlocked = set()
if "current_traffic" not in st.session_state:
    st.session_state.current_traffic = random.choice(TRAFFIC_DATA)
if "last_result" not in st.session_state:
    st.session_state.last_result = None

# タブを作成
tab1, tab2 = st.tabs(["🎮 防衛ゲーム", f"📖 用語図鑑 ({len(st.session_state.unlocked)}/{len(TRAFFIC_DATA)})"])

# --- タブ1：防衛ゲーム ---
with tab1:
    col1, col2, col3 = st.columns(3)
    col1.metric("サーバHP", "❤️" * st.session_state.hp)
    col2.metric("防衛スコア", f"{st.session_state.score} pt")
    col3.metric("図鑑コンプリート", f"{len(st.session_state.unlocked)} / {len(TRAFFIC_DATA)}")

    st.divider()

    # 直前の解説を表示
    if st.session_state.last_result:
        res = st.session_state.last_result
        if res["correct"]:
            st.success(f"✅ 正解！ 【{res['term']}】を見抜きました！")
        else:
            st.error(f"❌ ミス！ 正体は【{res['term']}】でした。")
        
        with st.expander("💡 今回の用語解説を読む", expanded=True):
            st.write(f"【解説】 {res['desc']}")
            st.write(f"【対策】 {res['defense']}")

    # ゲームオーバー判定
    if st.session_state.hp <= 0:
        st.error("💥 サーバがダウンしました！図鑑で復習して再挑戦しましょう。")
        if st.button("🔄 最初からやり直す（図鑑は引き継ぎ）"):
            st.session_state.score = 0
            st.session_state.hp = 3
            st.session_state.last_result = None
            st.session_state.current_traffic = random.choice(TRAFFIC_DATA)
            st.rerun()
    else:
        traffic = st.session_state.current_traffic
        st.subheader("📡 受信したリクエスト")
        st.code(f"送信元IP: {traffic['ip']}\nリクエスト内容: {traffic['req']}", language="http")

        btn_col1, btn_col2 = st.columns(2)

        def judge(action_is_block):
            is_correct = (action_is_block == traffic["is_attack"])
            if is_correct:
                st.session_state.score += 100
                st.session_state.unlocked.add(traffic["id"])
            else:
                st.session_state.hp -= 1
            
            st.session_state.last_result = {
                "correct": is_correct,
                "term": traffic["term"],
                "desc": traffic["desc"],
                "defense": traffic["defense"]
            }
            st.session_state.current_traffic = random.choice(TRAFFIC_DATA)

        with btn_col1:
            if st.button("✅ 許可する（Allow）", use_container_width=True):
                judge(False)
                st.rerun()
        with btn_col2:
            if st.button("🚫 遮断する（Block）", use_container_width=True):
                judge(True)
                st.rerun()

# --- タブ2：用語図鑑 ---
with tab2:
    st.subheader("📖 サイバーセキュリティ用語図鑑")
    st.write("ゲームで正解した用語がアンロックされていきます。")
    
    # 進捗バー
    progress = len(st.session_state.unlocked) / len(TRAFFIC_DATA)
    st.progress(progress)

    for item in TRAFFIC_DATA:
        if item["id"] in st.session_state.unlocked:
            with st.expander(f"🔓 {item['term']}"):
                st.code(item["req"], language="http")
                st.write(f"【解説】 {item['desc']}")
                st.write(f"【対策】 {item['defense']}")
        else:
            st.write("🔒 ？？？ （ゲームで見抜くと解放されます）")
