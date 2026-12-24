import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
st.write("最初の一歩")
import streamlit as st
import random

st.set_page_config(page_title="ファイアウォール・ディフェンダー", page_icon="🛡️")

st.title("🛡️ ファイアウォール・ディフェンダー")
st.write("飛んでくる通信リクエストを見て、正常なら【許可】、攻撃なら【遮断】してください！")

# 通信データのリスト（正常な通信とサイバー攻撃）
TRAFFIC_DATA = [
    {"req": "GET /index.html HTTP/1.1", "ip": "192.168.1.10", "is_attack": False, "reason": "通常のトップページ閲覧リクエストです。"},
    {"req": "GET /login?user=admin' OR '1'='1", "ip": "203.0.113.45", "is_attack": True, "reason": "SQLインジェクション攻撃の典型的なパターンです！"},
    {"req": "POST /contact (name=Tanaka)", "ip": "198.51.100.12", "is_attack": False, "reason": "一般的なお問い合わせフォームの送信です。"},
    {"req": "GET /../../etc/passwd", "ip": "45.33.22.11", "is_attack": True, "reason": "ディレクトリトラバーサル（重要ファイルの不正閲覧）攻撃です！"},
    {"req": "GET /search?q=<script>alert('hack')</script>", "ip": "185.220.101.5", "is_attack": True, "reason": "XSS（クロスサイトスクリプティング）攻撃です！"},
    {"req": "GET /images/logo.png HTTP/1.1", "ip": "192.168.1.25", "is_attack": False, "reason": "画像ファイルを読み込む正常なリクエストです。"},
    {"req": "POST /admin/login (1秒間に500回連続試行)", "ip": "91.121.88.200", "is_attack": True, "reason": "ブルートフォース（総当たり）攻撃です！"},
    {"req": "GET /api/weather?city=Kumamoto", "ip": "133.95.10.1", "is_attack": False, "reason": "天気情報を取得する正常なAPIリクエストです。"}
]

# ゲームの状態を初期化
if "score" not in st.session_state:
    st.session_state.score = 0
    st.session_state.hp = 3
    st.session_state.turn = 1
    st.session_state.current_traffic = random.choice(TRAFFIC_DATA)
    st.session_state.message = ""
    st.session_state.game_over = False

# ステータス表示
col1, col2, col3 = st.columns(3)
col1.metric("サーバHP", "❤️" * st.session_state.hp)
col2.metric("防衛スコア", f"{st.session_state.score} pt")
col3.metric("現在のターン", f"{st.session_state.turn} / 5")

st.divider()

# ゲーム終了判定
if st.session_state.hp <= 0:
    st.error("💥 サーバがダウンしました！攻撃を防ぎきれませんでした...")
    st.session_state.game_over = True
elif st.session_state.turn > 5:
    st.success(f"🎉 防衛成功！すべての通信を処理しました！最終スコア: {st.session_state.score} pt")
    st.balloons()
    st.session_state.game_over = True

# プレイ中の画面
if not st.session_state.game_over:
    traffic = st.session_state.current_traffic
    st.subheader("📡 受信したリクエスト")
    st.code(f"送信元IP: {traffic['ip']}\nリクエスト内容: {traffic['req']}", language="http")

    if st.session_state.message:
        st.info(st.session_state.message)

    btn_col1, btn_col2 = st.columns(2)
    
    def judge(action_is_block):
        if action_is_block == traffic["is_attack"]:
            st.session_state.score += 100
            st.session_state.message = f"✅ 正解！ {traffic['reason']}"
        else:
            st.session_state.hp -= 1
            st.session_state.message = f"❌ ミス！ {traffic['reason']}"
        st.session_state.turn += 1
        st.session_state.current_traffic = random.choice(TRAFFIC_DATA)

    with btn_col1:
        if st.button("✅ 許可する（Allow）", use_container_width=True):
            judge(False)
            st.rerun()
    with btn_col2:
        if st.button("🚫 遮断する（Block）", use_container_width=True):
            judge(True)
            st.rerun()

# リセットボタン
if st.session_state.game_over:
    if st.button("🔄 もう一度プレイする"):
        st.session_state.score = 0
        st.session_state.hp = 3
        st.session_state.turn = 1
        st.session_state.current_traffic = random.choice(TRAFFIC_DATA)
        st.session_state.message = ""
        st.session_state.game_over = False
        st.rerun()
