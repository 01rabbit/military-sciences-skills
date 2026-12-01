# military-sciences-skills

![軍事科学の50章を、セキュリティ運用の9つのスキルに](docs/banner.png)

[English](README.md) | 日本語

軍事科学の研究成果を、セキュリティの実務で使える手順に組み直した Claude 用のスキル集です。

もとにしたのは Springer から 2026 年にオープンアクセスで出た *Handbook of Military Sciences*（Anders McD Sookermany 編、全50章、CC BY 4.0）です。作戦論、インテリジェンス、軍事史、政軍関係、軍事心理学、リーダーシップ、軍事経済学、兵站、ミリタリーデザインと幅広い分野を扱っています。SOC や CSIRT の運用、脅威分析、セキュリティ組織の設計といった仕事には、軍が長年かけて研究してきた問題とよく似たものが多くあります。限られた人員と道具をどこに振り向けるか、強い権限を持つ部門をどう統制するか、ストレスの高い現場で人をどう支えるか、といった問題です。そこで、各章の知見を問いと手順に置き換え、9つのスキルにまとめました。全50章がいずれかのスキルから参照されています（[docs/coverage.md](docs/coverage.md)）。

## スキル一覧

| スキル | 使う場面 |
|---|---|
| [military-sciences-lens](skills-ja/military-sciences-lens/SKILL.md) | CTI、脅威分析、アトリビューション、作戦や対策の設計、意思決定のレビューに、作戦術を含む軍事科学の枠組みを分析のレンズとして当てる |
| [wicked-problem-design](skills-ja/wicked-problem-design/SKILL.md) | 防御態勢の見直しや技術戦略のように、問題の定義そのものが定まらない問題を、ミリタリーデザインの方法で枠組みから組み直す |
| [scarce-capability-operations](skills-ja/scarce-capability-operations/SKILL.md) | 人員と道具が限られた SOC や CSIRT で、能力の配分、集中と分散の指揮、計画的対応と即応の両立、提携先との連携、アラートや画面を設計する |
| [high-stress-team-ops](skills-ja/high-stress-team-ops/SKILL.md) | 高ストレス下のチームについて、訓練や演習を設計し、燃え尽きと離脱を防ぎ、倫理的な逸脱のリスクを点検する |
| [security-team-leadership](skills-ja/security-team-leadership/SKILL.md) | リーダーシップ、凝集性、非公式なリーダー、多様性と包摂、兼務・待機要員による増員、家族との両立、机上演習を考える |
| [people-and-hybrid-org](skills-ja/people-and-hybrid-org/SKILL.md) | 意識向上のナッジ、離職・採用・人員計画のデータ分析、正社員・委託・外部ベンダーが混ざる組織を設計する |
| [security-function-governance](skills-ja/security-function-governance/SKILL.md) | 特権管理者、レッドチーム、SOC、社内調査部門など強い権限を持つ機能を、経営や監督側がどう統制し、どう助言を受けるかを設計する |
| [security-resource-economics](skills-ja/security-resource-economics/SKILL.md) | 予算の説明と比較、成果指標の設計、共同防衛での費用負担とただ乗り、委託先を含む資源と説明責任を管理する |
| [evidence-and-case-inquiry](skills-ja/evidence-and-case-inquiry/SKILL.md) | 過去のインシデントや歴史事例から教訓を引き出し、攻撃主体の語りや戦略文化を読み、調査を設計し、自分の分析の前提を点検する |

スキルには英語版と日本語版があります。原著の英文をもとに書いた英語版（`skills/`）を正とし、日本語版（`skills-ja/`）はそれに合わせています。両者が同じ章を引用しているかは `scripts/check.py` で点検しています。

## 書き方の約束

どのスキルも、原著が述べていることと、それをセキュリティに当てはめた部分を分けて書いています。原著の主張や数値には章番号を添え、当てはめは日本語版では「（類推）」、英語版では「Application (by analogy)」と明記しました。軍の研究で確かめられたことが、そのまま企業のセキュリティチームにも当てはまるとは限らないからです。スキルを使った応答も同じ区別を保つように指示してあります。

数値や研究結果は、原著の本文と照合してから載せています。誤りを見つけたら Issue で知らせてください。

## 使い方

### claude.ai

[Releases](../../releases) から使いたいスキルの zip をダウンロードし、Claude の設定画面にあるスキルの追加からアップロードします。`<スキル名>-ja.zip` が日本語版、`<スキル名>.zip` が英語版です。どちらも同じスキル名で入るので、スキルごとにどちらか一方を選んでください。手元で zip を作る場合は次のコマンドを使います。

```sh
python3 scripts/package.py   # dist/<スキル名>.zip と dist/<スキル名>-ja.zip ができる
```

### Claude Code

`skills-ja/`（日本語版）または `skills/`（英語版）の下のフォルダを、そのままスキルの置き場所にコピーします。

```sh
cp -r skills-ja/* ~/.claude/skills/           # 自分のすべてのプロジェクトで使う場合
cp -r skills-ja/* <プロジェクト>/.claude/skills/  # 特定のプロジェクトだけで使う場合
```

## 構成

```
skills/<スキル名>/SKILL.md      スキル本体（英語版）
skills-ja/<スキル名>/SKILL.md   スキル本体（日本語版）
docs/chapters.json              原著の章題と章ごとの著作権者
docs/coverage.md                章とスキルの対応表（自動生成）
docs/banner.png                 README冒頭のバナー
docs/social-preview.png         GitHub のソーシャルプレビュー画像（1280×640）
scripts/check.py                2言語の検証と対応表の生成
scripts/package.py              スキルと言語ごとの zip 作成
```

どちらかの言語でスキルを追加・修正したら `python3 scripts/check.py --write` を実行して対応表を更新してください。プルリクエストでは GitHub Actions が同じ検証を行い、`v` で始まるタグを打つと zip を添付したリリースが作られます。

## 注意

このスキル集は、組織の運営や分析の考え方を整理するためのものです。軍事作戦や攻撃の手順を教えるものではありません。また、原著は軍を対象とした研究であり、ここでの当てはめは作成者の解釈です。重要な判断に使うときは、原著の該当章にあたって確かめてください。

## 出典とライセンス

Sookermany, A. M. (ed.) *Handbook of Military Sciences*. Springer Nature Switzerland, 2026. https://doi.org/10.1007/978-3-030-27279-1 （CC BY 4.0）

このリポジトリは原著を要約・再構成した翻案物で、同じく [CC BY 4.0](LICENSE) で提供します。章ごとの著作権者と、原著に加えた変更は [NOTICE.md](NOTICE.md) にまとめています。原著の著者、編者、出版社とは関係のない個人のプロジェクトです。
