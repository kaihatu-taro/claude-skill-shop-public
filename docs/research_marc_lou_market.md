# 調査レポート: Marc Lou + Claude Code Skill 教材販売市場

**調査日**: 2026-05-03
**調査者**: Claude Code Agent (general-purpose subagent)
**目的**: 70歳・丘さんの「Claude Code Skill / 教材販売事業」立ち上げ判断材料

---

## A. Marc Lou

フランス人インディーハッカー。2021年無職→2024年Product Hunt年間Maker、2026年も連覇（公表）。**2025年売上 $1,032,000（公表値・本人ニュースレター）**。

主力製品（21製品の積み上げモデル）:
- **ShipFast**: Next.js ボイラープレート、$199-299買い切り、7,500人購入
- **CodeFast**: コーディング講座、$169-299、4,279生徒、ローンチ2日で$92K
- **DataFast** 他

特徴:
- 粗利約90%
- 社員ゼロ・1人運営
- X(Twitter) 50K人フォロワーが集客の核
- "Build in Public" 戦略・進捗を全公開

---

## B. Claude Code Skill 市場（2026-05時点）

### 公式機能化
**2025年12月18日にAnthropicが Agent Skills 仕様（SKILL.md）をオープン標準化**。

48時間以内に主要ツールが採用:
- VS Code
- OpenAI Codex
- ChatGPT

2026年3月までに32ツールが対応:
- Gemini CLI
- JetBrains Junie
- Cursor
- Cline
- Aider
- 等

### 配布チャネル

1. **公式 Anthropic Marketplace**
   - `/plugin marketplace add https://marketplace.anthropic.com`
   - claude-plugins-official レポジトリ

2. **GitHub**
   - anthropics/skills（公式無料Skill）
   - daymade/claude-code-skills 等で140+の無料Skill

3. **個人販売プラットフォーム**
   - Gumroad
   - Lemon Squeezy
   - note（日本市場）

### 既存販売例
- **Mark Kashef** 「Claude Code Skills Guide」（Gumroad）
- **Usama Akram** 「300+ Claude Skills」（Gumroad）
- **godsol** 「Claude Code Generation Secrets」（Gumroad）
- **こうめい** 『Claude Code × 売れる有料note量産術』 ¥11,800（note・Skillファイル9本付）

### 価格帯
| 種別 | 価格 |
|---|---|
| 単品Skill | €5-15 |
| ガイド系 | $19-29 |
| コース系 | $99-299 |
| 日本note | ¥1,280〜¥30,000 |

### 認知の急拡大要因
**Sahil Lavingia（Gumroad創業者）が自身のSkillをOSS化** → SNSで波及

---

## C. AI開発教材販売市場全体

### Gumroad（2025年実績）
- 累計売上 $2億規模
- **Software Development カテゴリ $65.8M（製品平均 $60,814）= トップ**
- コース平均: 115販売 × $95.74

### 個人クリエイターの典型的成功例
- LifeMathMoney（自己啓発）
- Barron van Den Berg（Notionテンプレ $2M累計）
- Marc Lou ShipFast（初日$6Kは X 50K人フォロワーが牽引）

### Udemy
- 「Claude Code – The Practical Guide」「Complete Claude Code Masterclass [2026]」など20+講座
- 価格 $10-20 の薄利多売

### 年¥1,000万級の典型像
- Twitter/Xで1万人以上のフォロワー
- "Build in Public" 戦略
- ニッチ特化
- 価格 $20以上
- 評価 4.4以上

### 参入のハードル
**集客 ＞ コンテンツ品質**

良いコンテンツでも認知されなければ売れない。
Marc LouのShipFast初日$6KもX 50K人フォロワーがあったから。

---

## D. 70歳日本人クリエイターの参入戦略

### 推奨：日本市場先行 ＋ 英語圏ピギーバック

**理由**:
1. 日本のClaude Code教材市場はnoteで2026年に毎月新作が出る成長期・日本語供給は薄い
2. 70歳・実務経験豊富・空き家Rumi等のリアル事例は「肩書きの信頼性」で若手インディーハッカーが真似できない差別化
3. 英語直販はノンネイティブでも可・X運用が肝・最初は翻訳代行で十分

### 活かせる資産
- **(a) 26+プロジェクトの実Skillファイル群**（A愛秘書Rumi/空き家Rumi/動画工房）→「実戦Skillパック」化
- **(b) Supabase RLS等の失敗→対策ナレッジ**→「企業向け安全運用Skill」
- **(c) Claude Code 日次運用ノウハウ**（おはよう/おやすみ・メモリ管理）→ シニア起業家向けコンテンツ

### 落とし穴（要警戒）
1. ❌ Skill単品$10は薄利、最初からコース/バンドル($79-299)推奨
2. ❌ Anthropic公式無料Skillとの差別化必須（業務特化＋日本企業文脈）
3. ❌ Xアカウント0からのスタートは半年〜1年覚悟
4. ❌ 動画工房・空き家Rumi等の本業を圧迫しないよう「副産物としての教材化」に徹する

---

## E. 推奨アクションプラン（90日）

### Day 1-30（土台）
- noteで¥1,980「Claude Code おはよう/おやすみ運用術」を1本リリース（既存memory運用そのまま教材化）
- X日本語アカウント開設、毎日1投稿（実プロジェクト進捗の公開）
- 既存Skillファイル3本をGitHub公開（無料・認知獲得）

### Day 31-60（拡張）
- Gumroadで英語版「Claude Code Skills for Solopreneurs」$29を投入
- 日本のnoteに第2弾¥4,980「実戦Skillパック10本」（Rumi系から流用）
- ProductHunt風の日本市場（noteランキング/Zenn）でローンチ

### Day 61-90（収益化）
- バンドル販売：日本語$99/英語$149（コース動画3-5時間＋Skill 15本）
- A愛秘書Rumiの法人顧客5社に「自社Skill開発研修」¥30万を提案（B2B最高単価）
- 売上$3K/月（≒¥45万）到達で本格Xマーケ強化、未達なら動画工房Rumiへ集中切替

---

## 出典URL

### Marc Lou
- https://newsletter.marclou.com/p/i-made-1-032-000-in-2025
- https://indiepattern.com/stories/marc-lou/
- https://www.starterstory.com/marc-lou-shipfast
- https://shipfa.st/
- https://codefa.st/
- https://www.indiehackers.com/post/tech/marc-lou-launches-coding-course-codefast-makes-92k-in-two-days-0bmnoYSUCBPO5xjJpk88

### Claude Code Skill
- https://github.com/anthropics/skills
- https://github.com/anthropics/claude-plugins-official
- https://claude.com/platform/marketplace
- https://sdtimes.com/ai/this-week-in-ai-updates-anthropic-makes-skills-an-open-standard-gpt-5-2-codex-released-and-more-december-19-2025/
- https://www.paperclipped.de/en/blog/agent-skills-open-standard-interoperability/
- https://aiproductivity.ai/news/sahil-lavinghia-claude-code-skills/

### Skill販売実例
- https://markkashef.gumroad.com/l/claude-code-skills-guide
- https://usamaakrm.gumroad.com/l/claude-skills
- https://dev.to/manja316/how-to-build-a-claude-code-skill-that-actually-sells-on-gumroad-4kdm
- https://note.com/samurai_worker/n/n02b081408d39

### Gumroad / 教材市場
- https://insightraider.com/en/answers/what-digital-products-sell-best-on-gumroad
- https://dev.to/solobillions/i-analyzed-146k-gumroad-products-heres-what-actually-makes-money-5e8i
- https://medium.com/@theethicalhustle/from-zero-to-2m-why-gumroad-became-the-go-to-platform-for-digital-creators-in-2025-9adfa2a1df68
- https://www.udemy.com/topic/claude-code/
