import random
from datetime import date

import streamlit as st

# -----------------------------
# 基本設定
# -----------------------------
st.set_page_config(
    page_title="超かんたん宝くじ占い",
)

st.title("🎯 超かんたん宝くじ占い")
st.write("今日の宝くじ運をチェックしてみよう！")


# -----------------------------
# 入力UI
# -----------------------------
lottery_type = st.selectbox(
    "占いたいくじの種類を選んでね",
    [
        "ジャンボ宝くじ",
        "ロト系（ロト6・ロト7・ミニロト）",
        "スクラッチ",
        "地域くじ（ブロックくじなど）",
        "その他",
    ],
)

st.write("※これはエンタメ用だよ。お金の使いすぎ注意⚠")


# -----------------------------
# 占いロジック
# -----------------------------
def get_lottery_fortune(l_type: str):

    today = date.today()
    seed_str = f"{today.isoformat()}_{l_type}"
    random.seed(seed_str)

    # 運勢ランクとメッセージ
    ranks = [
        ("★★★★★", "大チャンス！波に乗っていこう！"),
        ("★★★★☆", "良い流れが来ているよ。少しだけ買うのも◎"),
        ("★★★☆☆", "よくも悪くも普通運。無理しない範囲で楽しんで。"),
        ("★★☆☆☆", "今日は研究デーかも。買うより観察のほうが吉。"),
        ("★☆☆☆☆", "休養日。今日は温存しよう。"),
    ]
    rank, rank_message = random.choice(ranks)

    # 買い方アドバイス
    buy_advice_list = [
        "連番を少しだけ。",
        "バラを数枚だけ。",
        "どうしても買うなら3枚以内にしておこう。",
        "買わずに情報収集の日にするのが吉。",
        "いつもの売り場を試してみると良いかも。",
        "新しい売り場に行ってみると運気UPの予感。",
    ]
    buy_advice = random.choice(buy_advice_list)

    # ラッキーアクション
    lucky_actions = [
        "財布のレシートを全部捨てる。",
        "玄関を軽く掃除する。",
        "空を見上げて深呼吸を3回。",
        "お金に『ありがとう』と言ってなでる。",
        "温かい飲み物でリラックス。",
    ]
    lucky_action = random.choice(lucky_actions)

    # ラッキーナンバー（1〜43から6つ）
    numbers = random.sample(range(1, 44), 6)
    numbers = sorted(numbers)

    # 時間帯のおすすめ
    time_advice_list = [
        "午前（9〜11時ごろ）が吉！",
        "午後（13〜15時ごろ）が吉！",
        "夕方（17〜19時）が吉！",
        "今日は買わずに様子見が吉。",
    ]
    time_advice = random.choice(time_advice_list)

    return rank, rank_message, buy_advice, lucky_action, numbers, time_advice


# -----------------------------
# ボタン＆結果表示
# -----------------------------
if st.button("今日の宝くじ運を見る"):
    (
        rank,
        rank_message,
        buy_advice,
        lucky_action,
        numbers,
        time_advice,
    ) = get_lottery_fortune(lottery_type)

    st.subheader("🔮 今日の結果")
    st.markdown(f"### {lottery_type} の運勢：**{rank}**")
    st.write(rank_message)
    st.write("")

    st.write(f"**📝 買い方アドバイス：** {buy_advice}")
    st.write(f"**✨ ラッキーアクション：** {lucky_action}")

    st.markdown("---")

    st.markdown("### 🎲 ラッキーナンバー（ロト風）")
    st.markdown(f"**{', '.join(map(str, numbers))}**")

    st.markdown("### 🕒 おすすめ時間帯")
    st.markdown(f"**{time_advice}**")

    st.caption("※毎日結果は変わるよ。エンタメとして楽しんでね！")

else:
    st.info("↑ ボタンを押すと、今日の宝くじ運が出るよ！")
