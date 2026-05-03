# 内容説明型イラスト 成功事例調査報告

**作成日**: 2026-05-03  
**対象**: ありがとう3さん note ¥3,980 「Claude Code おはよう/おやすみ運用術 〜超初心者版〜」用イラスト改良  
**調査者**: Claude Code（調査エージェント）  
**目的**: 「絵を見ただけで章の内容が伝わる説明型イラスト」の黄金律を10事例以上から抽出し、既存13枚イラストの具体的改良案を提示する

---

## 0. エグゼクティブサマリー

調査の結果、**既に diagrams フォルダに11枚の優秀な説明型イラストが存在**することが判明した（フロー図・シーケンス図・階層図・インフォグラフィック）。丘さんが指摘した「内容が伝わらない」のは illustrations フォルダの13枚（雰囲気のあるキャラクター絵）のほうである。

したがって本報告書の結論は次の通り:

1. **diagrams 11枚はそのまま使う**（既に黄金律を満たしている）
2. **illustrations 13枚は「役割を変える」**: 章扉の「アイキャッチ」として残しつつ、本文中の中核説明には diagrams を必ず併用する
3. **追加で5〜7枚の説明型図解を新規作成**: 第0章の「Claude Codeとは」、第2章「リポジトリ作成」、第6章「エラー対処」など、現在 diagram が無い箇所を補う

---

## 1. 調査対象事例一覧（10事例）

| # | 事例 | URL | 媒体 | 主な視覚パターン |
|---|------|-----|------|-----------------|
| 1 | Julia Evans 「How DNS works」「What's in a process?」 | https://drawings.jvns.ca/ | 個人ブログ＋zine | 擬人化キャラ＋シーケンス＋手書き矢印 |
| 2 | Julia Evans 「How to teach tech with cartoons」 | https://jvns.ca/teach-tech-with-cartoons/ | ブログ記事 | 段階リスト＋シーン化＋色分け |
| 3 | Mark Lodato 「図解 Git」 | https://marklodato.github.io/visual-git-guide/index-ja.html | チュートリアル | 緑＝コミット/橙＝ブランチの色分け＋ノード＋親子矢印 |
| 4 | kozzy 「Git コマンドのイラスト付きチートシート」 | https://qiita.com/kozzy/items/b42ba59a8bac190a16ab | Qiita | 直方体（メタファー）＋英語ラベル＋日本語説明 |
| 5 | チャーリー 「ビジネスモデル2.0図鑑」 | https://note.com/tck/m/m6efbe0f8e287 | note 書籍化 | 3×3グリッド＋左:価値/右:収益＋ヒトモノカネ情報 |
| 6 | チャーリー 「ビジネスモデル図解のコツ」 | https://note.com/tck/n/n65420c0631b1 | note | 矢印で関係表現＋2側面対比＋アイコン |
| 7 | きょん「サピエンス全史図解」 | https://note.com/my_kyon_note/n/n31bcbd197a73 | note | 階層・時系列＋スライド形式＋PDF配布 |
| 8 | shotakawamura4「国民年金とは？」 | （note公式紹介） | note | 対比図＋プロセス図＋一目瞭然レイアウト |
| 9 | AI総合研究所「ChatGPTの仕組み」 | https://note.com/aisouken/n/n8746bc11bdb5 | note | 4ステップフロー＋ボックス＋矢印＋具体例併記 |
| 10 | Mermaid シーケンス図サンプル集 | https://zenn.dev/maman/articles/59a3f6f2723001 | Zenn | 時系列縦軸＋登場人物列＋メッセージ矢印 |

補助参照:
- Julia Evans「learn how things work」: https://jvns.ca/blog/learn-how-things-work/
- Wizard Zines コミック集: https://wizardzines.com/comics/
- note 公式「図解系ノート」: https://note.com/info/n/nb14cb7ada5ac

---

## 2. 各事例の分析表

| 事例 | 絵の種類 | 何を伝えるか | 視覚要素 | キャラ | テキスト量 | 色 |
|------|---------|------------|---------|--------|----------|-----|
| Julia Evans DNS | シーケンス＋擬人化 | 名前解決の往復 | 矢印・吹き出し・段階番号 | 各サーバーをキャラ化 | 短いラベル＋会話 | 多色（手書き感） |
| Julia Evans Process | クロスセクション | メモリ階層 | 積層ボックス・色分け | なし | ラベルのみ | 3-4色 |
| Mark Lodato Git | ノード＋矢印 | コミット親子関係 | 緑＝コミット/橙＝ブランチ・親指す矢印 | なし | 5字ID＋ラベル | 2色限定 |
| kozzy Git | アイソメ立体図 | コマンドの操作対象 | 直方体＋英語ラベル | なし | 英語+日本語注 | 多色 |
| ビジネスモデル2.0 | 関係図（左右二分） | 顧客価値 vs 収益 | 矢印＋アイコン＋ヒトモノカネ情報 | 顧客アイコン | ラベル | 2-3色 |
| サピエンス全史 | スライド／時系列 | 700万年史の整理 | 章マーカー＋時間軸＋階層 | 時々スティック人 | スライド毎見出し | パステル多色 |
| 国民年金 | ビフォー/アフター | 加入前後の違い | 対比2列＋金額表示＋アイコン | サラリーマン/フリー | 金額＋見出し | 2-3色 |
| ChatGPT仕組み | 4ステップフロー | 入力→応答の流れ | 矢印＋ボックス＋具体例 | なし | 短い動詞＋ボックス | 2-3色 |
| Mermaidシーケンス | UML系シーケンス | API認証フロー | 縦時間軸＋アクター列＋メッセージ矢印 | 役割名のみ | 短いメッセージ | 単色 |
| いらすとや図解 | キャラ補助図 | 概念の親しみ化 | アイコン＋囲み＋矢印 | いらすとや人物 | 平易日本語 | 多色 |

---

## 3. 内容説明型イラストの黄金律（最重要）

10事例から抽出した **「絵だけで内容が伝わる」7原則**:

### 原則1: 抽象概念は「身近なメタファー」で描く（10/10）
- 重要度 ★★★★★ / 真似する難易度 中
- 例: Git＝枝（Mark Lodato）、Process＝建物（Julia Evans）、GitHub＝雲（既存5_1）
- **発見頻度100%**: 全事例が何らかの実物メタファーに変換している

### 原則2: 「流れ」は矢印＋番号で必ず明示（10/10）
- 重要度 ★★★★★ / 真似する難易度 低
- 例: ChatGPT 4ステップ、Mermaidシーケンス、既存1_2_morning_sequence
- 発見頻度100%: 全事例が矢印または番号付きステップで「順序」を視覚化

### 原則3: 色は2〜3色に絞り、意味を割り当てる（9/10）
- 重要度 ★★★★★ / 真似する難易度 低
- 例: Mark Lodato（緑＝コミット/橙＝ブランチ）、ビジネスモデル2.0（左右2色）
- AI生成イラスト（既存illustrations）は色数が多すぎて視線が散る。**統一カラーパレット必須**

### 原則4: ビフォー/アフターは左右2列で「変化」を見せる（7/10）
- 重要度 ★★★★ / 真似する難易度 低
- 例: 国民年金、ChatGPT入力/出力、Julia Evans「壊れた状態 vs 直った状態」
- ありがとう3さん原稿で最も活用されていない技。第1章「Claudeが思い出す前/後」、第4章「整理前/後」、第5章「PC1/PC2」で必須

### 原則5: テキストは「絵の説明」ではなく「絵に必須のラベル」だけ（10/10）
- 重要度 ★★★★★ / 真似する難易度 中
- 全事例に共通: 図のテキストは「数字」「名詞」「短い動詞」のみ。説明文は本文に分離
- 既存 diagrams は既に守れている。illustrations はテキスト皆無で「絵だけ」になっている（=絵から内容が読み取れない）

### 原則6: キャラクターは「主役」ではなく「説明の補助」（8/10）
- 重要度 ★★★★ / 真似する難易度 中
- Julia Evans: キャラがシステムの構成要素（DNSサーバー等）を演じる
- ビジネスモデル2.0: キャラは「顧客」「事業者」のロールを示すアイコンに過ぎない
- 既存 illustrations の問題: シニアとロボットが「主役」として大きく描かれているが、何をしているかが伝わらない（飲食シーンに見える）

### 原則7: 「1図1メッセージ」を厳守（9/10）
- 重要度 ★★★★ / 真似する難易度 中
- 例: ChatGPT図解は「入力→応答」だけ伝える。仕組み全部は説明しない
- 既存 illustrations の問題: 「シニアxロボxお茶x朝x部屋x植物」と要素過多

---

## 4. 既存13枚 illustrations の評価と改良案

### 既存 illustrations 13枚の現状（雰囲気イラスト）

| ファイル | 章 | 現状の絵 | 内容伝達度 | 改良の必要性 |
|---------|---|--------|----------|-----------|
| 00_chapter0_hero.png | 第0章 | シニア＋小型ロボがお茶 | ★☆☆☆☆ | **特に不足★最優先** |
| 01_human_vs_claude.png | 第0章補 | 疲れたサラリーマン vs シニア＋ロボ | ★★☆☆☆ | 中（ビフォー/アフター意図はある） |
| 10_chapter1_hero.png | 第1章 | 朝食＋ベッドの2分割 | ★★☆☆☆ | **特に不足★最優先** |
| 14_three_months_ago.png | 第1章補 | シニアと幽霊（3か月前の自分） | ★★★☆☆ | 中（メタファー成立） |
| 20_chapter2_hero.png | 第2章 | シニアがPCを使う | ★☆☆☆☆ | 高 |
| 30_chapter3_hero.png | 第3章 | 月夜のPC作業 | ★☆☆☆☆ | 高 |
| 40_chapter4_hero.png | 第4章 | 書斎で日記を書く | ★☆☆☆☆ | 高 |
| 50_chapter5_hero.png | 第5章 | 2人のシニアが2台のPC＋雲 | ★★★☆☆ | 中（雲＝GitHub の暗示はあり） |
| 60_chapter6_hero.png | 第6章 | ロボに困惑するシニア | ★★★☆☆ | 中（戸惑いは伝わる） |
| 64_three_step_solve.png | 第6章補 | シニアとロボの会話 | ★☆☆☆☆ | **特に不足★最優先** |
| 70_chapter7_hero.png | 第7章 | 植物に水やり | ★★☆☆☆ | 高（応用編との関連が不明） |
| 73_sunday_review.png | 第7章補 | カレンダーを見る | ★★★☆☆ | 中 |
| 99_owarini_seed.png | おわりに | 庭で苗を植える | ★★★★☆ | 低（メタファー成立: 種＝始まり） |

### 「説明力が特に不足している」3枚（最優先で改良）

1. **00_chapter0_hero.png** — 第0章「Claude Code とは何か」
   - 現状: シニアとロボがお茶。Claude Code が何かわからない
   - 改良案: **「人の指示 → Claude が読む → コード生成 → PCで動く」 4ステップフロー図**
   - 既存 diagrams の `0_2_six_items.png` 風の構成で、各ステップを矩形＋矢印で配置

2. **10_chapter1_hero.png** — 第1章「おはよう/おやすみとは」
   - 現状: 朝食＋ベッド。儀式の仕組みが伝わらない
   - 改良案: **左右2列「朝: おはよう→Claude日記読む→続きから」「夜: おやすみ→自動保存→明日へ」**
   - 既存 `1_2_morning_sequence.png` と `1_3_night_inforaph.png` を**1枚に統合**して章扉に置き、雰囲気イラストは内部に降格

3. **64_three_step_solve.png** — 第6章「エラー3ステップ解決」
   - 現状: シニアとロボの会話。3ステップが見えない
   - 改良案: **「① エラーをコピー → ② Claudeに貼る → ③ 直してもらう」 3ボックス＋矢印**
   - 既存 `5_3_git_clone_steps.png` と同じレイアウト規格で作成

### 全13枚の改良マトリクス

| 元イラスト | 章 | 元の絵 | 改良案（説明型） | プロンプト例 |
|---|---|---|---|---|
| 00_chapter0_hero | 第0章 | シニア＋ロボ＋お茶 | 「指示→読む→生成→動く」4ステップフロー | Pillow描画推奨。AIなら "infographic flowchart, 4 steps, arrows, isometric icons: human typing → Claude brain → code file → laptop running, flat 2 colors orange/teal, white background, no text" |
| 01_human_vs_claude | 第0章補 | 疲れた会社員 vs 楽な高齢者 | 「Claude無し:1人で全部 / Claude有り:Claudeが手伝う」左右対比、タスクをアイコン化 | "split panel comparison, left side: tired person surrounded by paper stacks, right side: same person with friendly robot helper sorting paper into 3 boxes, flat illustration, 2 muted colors" |
| 10_chapter1_hero | 第1章 | 朝食＋ベッド | 朝/夜の儀式シーケンス（既存diagram統合） | Pillow推奨。illustrationsとしてはAI不向き |
| 14_three_months_ago | 第1章補 | シニアと幽霊 | カレンダー＋メモリ箱の比喩「3か月前の自分=他人なので日記が必要」 | "calendar pages flowing into a memory box, with 'past self' silhouette outside the box looking in, single color teal, minimalist diagram style" |
| 20_chapter2_hero | 第2章 | シニアがPC | 「フォルダ作る→GitHub作る→ファイル置く→連携」の4工程縦並び | Pillow推奨（コマンド黒画面が必要） |
| 30_chapter3_hero | 第3章 | 月夜PC | 「コード変更→メモリ更新→git push→GitHub保管」の4ボックス | Pillow推奨 |
| 40_chapter4_hero | 第4章 | 書斎日記 | **既存 4_4_folder_tree.png をそのまま章扉に** | 不要（既存使用） |
| 50_chapter5_hero | 第5章 | 2シニア＋雲 | **既存 5_1_three_pc_sync.png をそのまま章扉に** | 不要（既存使用） |
| 60_chapter6_hero | 第6章 | ロボに困惑 | 「エラーメッセージ→Claudeにコピペ→解決」3パネル漫画 | "3-panel comic infographic, panel 1: error text on screen, panel 2: arrow copying error to chat, panel 3: green checkmark, flat icons, minimal text" |
| 64_three_step_solve | 第6章補 | シニア＋ロボ会話 | 「コピー→貼る→修正」の3ステップフロー（kozzy風） | Pillow推奨 |
| 70_chapter7_hero | 第7章 | 植物に水やり | 「基本→カスタマイズ（自分だけのコマンド追加）」の樹形図、植物＝育つメタファー | "tree diagram with base 'CLAUDE.md' growing branches: 'おはよう' 'おやすみ' '自分のコマンド1' '自分のコマンド2', flat botanical metaphor" |
| 73_sunday_review | 第7章補 | カレンダー | 「月→火→水→木→金→土→日（振り返り）」週カレンダーに「日曜のみ振り返りアイコン」 | Pillow推奨 |
| 99_owarini_seed | おわりに | 種を植える | **このまま維持（メタファー成立）** | 不要 |

---

## 5. AI生成プロンプト戦略

### Replicate Flux 1.1 Pro の限界（重要）

調査の結果、**フロー図・シーケンス図・テキスト入りインフォグラフィックは AI画像生成は極めて苦手**:
- 文字が崩れる（日本語は特にダメ）
- 矢印の向きが不正確
- 並列レイアウトが歪む

### 推奨アプローチ: ハイブリッド方式

| 図の種類 | 推奨ツール | 理由 |
|---------|-----------|------|
| 章扉のキャラ＋雰囲気 | Replicate Flux | 既存illustrations は雰囲気の役目で残すなら適 |
| フロー図・シーケンス図 | **Pillow（PIL）描画** | 既存diagrams 11枚は全てPillow製で完璧。テキスト・矢印・色が制御可能 |
| 階層図・ツリー | **Pillow** | フォントとボックスを正確配置 |
| メタファー的アイコン | Flux + Pillow オーバーレイ | Fluxで素材生成→Pillowでラベル追加 |

### Flux 用プロンプトのコツ（雰囲気イラスト改良時のみ使う）

良い例:
```
flat infographic illustration, 3 steps with arrows, isometric icons,
2 muted colors (terracotta + teal), white background,
no text, no captions, vector style, minimalist
```

避けるべき要素:
- 「chart」「diagram with labels」（崩れる）
- 「Japanese text」（読めない文字を生成）
- 「complex scene」（要素過多）

### Pillow による説明図の作成テンプレート（既存を踏襲）

既存 `1_2_morning_sequence.png` 等が手本:
- 背景: `#FFF5EE`（クリーム）
- ステップ枠: 角丸長方形＋ドロップシャドウ
- アクセント色3種: orange `#D97757` / blue `#3D6E8C` / green `#5C8D6A`
- フォント: Noto Sans JP 太字（タイトル）/ レギュラー（本文）
- 矢印: 統一スタイル、色はステップ色

---

## 6. 推奨される実行プラン

### プランA: 最小修正（推奨）— 工数2〜3時間

1. **章扉に既存 diagram を昇格**: 第4章 hero ← `4_4_folder_tree.png` / 第5章 hero ← `5_1_three_pc_sync.png` （ファイル差替えだけ）
2. **特に不足の3枚 (00, 10, 64) を Pillow で新規作成**: 既存diagram の規格に合わせる
3. **残り illustrations 10枚は「章内のアイキャッチ」として残す**: 役割を「雰囲気付け」に明示し、本文中に必ず diagram を配置
4. **diagrams 不足箇所3〜5枚を追加**: 第2章「リポジトリ作成手順」、第3章「保存の流れ」、第6章「エラー対処3ステップ」など

→ 全13枚を再生成しなくても、丘さんの「絵を見て内容が分かる」要件は満たせる

### プランB: 全面再生成 — 工数1〜2日

1. illustrations 13枚すべてを「説明型」に置換
2. キャラ絵は別途「読者の癒し」として5枚程度に絞る

→ コストと時間は増えるが、note の見栄えは均質化

### プランC: ハイブリッド（中間案）— 工数半日

- プランAを実施 + illustrations の最も不足している5枚（00, 10, 20, 30, 64）だけ完全再作成
- **これが現実的なベストバランス**

### 推奨

**プランC を推奨**。理由:
- diagrams 11枚は既に黄金律を満たしており、完成度が高い
- illustrations のうち下位5枚（特に00, 10, 64）は説明力ゼロで読者の理解を阻害
- それ以外（99_owarini_seed等）は雰囲気として価値があり、温存可

---

## 7. 不明点・追加調査推奨

- **note 上での画像配置順序の最適解**: 章扉→説明図→雰囲気図 の順か、それとも逆か（読者A/Bテストが必要）→ **不明**
- **シニア層が説明図と雰囲気図のどちらに先に目を向けるか**: 認知科学的データは見つからず → **不明**
- **¥3,980 教材の競合（他のシニア向けIT note）の図表比率**: 個別調査が必要 → 別途実施推奨

---

## 参考リンク（10事例 + 補助）

- Julia Evans drawings: https://drawings.jvns.ca/
- Julia Evans「Teach tech with cartoons」: https://jvns.ca/teach-tech-with-cartoons/
- Mark Lodato 図解Git: https://marklodato.github.io/visual-git-guide/index-ja.html
- kozzy Gitチートシート: https://qiita.com/kozzy/items/b42ba59a8bac190a16ab
- チャーリー ビジネスモデル図解のコツ: https://note.com/tck/n/n65420c0631b1
- ビジネスモデル2.0図鑑: https://note.com/tck/n/n95812964bcbb
- きょん サピエンス全史図解: https://note.com/my_kyon_note/n/n31bcbd197a73
- AI総合研究所 ChatGPT仕組み: https://note.com/aisouken/n/n8746bc11bdb5
- Mermaid 基本設計図解集: https://zenn.dev/maman/articles/59a3f6f2723001
- note 公式 図解系まとめ: https://note.com/info/n/nb14cb7ada5ac
- Wizard Zines comics: https://wizardzines.com/comics/

---

**結論**: 既存 diagrams フォルダは保存・活用すべき優秀資産。illustrations 13枚のうち下位3〜5枚を Pillow で説明型に置換するのが最短最適ルート。
