# AI対話ボード

AI対話ボードは、AI との相談や設計レビューを進めるための [Agent Skills](https://agentskills.io/) 形式のスキルです。PC ブラウザで直接開ける単体の HTML ファイルを作成します。ボードでは、目的や前提を確認し、AI の質問に回答したり、選択した箇所にコメントを付けたりできます。合意した内容も同じボードで確認できます。

![AI対話ボードの利用例。目次、質問の選択肢、回答欄を表示](./AI対話ボード利用例.png)

## インストール

Mac／Windows の Codex と Claude Code で利用できます。配布元はリポジトリのデフォルトブランチです。

### ChatGPTアプリ
ChatGPTアプリ > プラグイン > 追加 > マーケットプレイスを追加 ボタンを押し、[GitHub リポジトリ](https://github.com/vrshuriken/ai-dialogue-board) の URL または `vrshuriken/ai-dialogue-board` を追加します。
追加後の画面でAI Dialogue Boardを選択し「プラグインをインストール」を押します。あるいは ChatGPTアプリ > プラグイン > ディレクトリを参照 > プラグインを検索 欄に「ai-dialogue-board」を入力し検索し表示されたai-dialogue-boardの+ボタンを押します。

### Codex

ターミナルで次のコマンドを実行し、新しいセッションを開きます。表示されない場合はアプリを再起動します。

```text
codex plugin marketplace add vrshuriken/ai-dialogue-board
codex plugin add ai-dialogue-board@ai-dialogue-board
```

### Claude Code

ターミナルで次のコマンドを実行し、新しいセッションを開きます。

```text
claude plugin marketplace add vrshuriken/ai-dialogue-board
claude plugin install ai-dialogue-board@ai-dialogue-board
```

### Claude のチャット／Cowork

プラグイン画面の **Add marketplace** で、[GitHub リポジトリ](https://github.com/vrshuriken/ai-dialogue-board) の URL または `vrshuriken/ai-dialogue-board` を追加します。個人用スキルとして使う場合は、リリースに添付された `ai-dialogue-board-skill-vX.Y.Z.zip` をアップロードする方法もあります。ローカルファイルを直接扱える範囲は実行環境によって異なります。 [Claude のプラグインガイド](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) · [カスタムスキルのアップロード手順](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## 使い方

1. AI に「この設計を相談するための AI対話ボードを作って」と伝えます。codexでは「@ai-dialogue-board」、Claudeでは「/ai-dialogue-board」とチャットしても使えます。
2. 作業フォルダに作成された HTML ファイルを PC ブラウザで直接開きます。HTML ファイルの作成先を指定した場合は、そのフォルダから開きます。AI の質問に回答し、必要な箇所にコメントを付けて「保存」を押します。
3. 「コピー」で保存済みの回答とコメントをコピーしてチャットに貼り付けるか、「コメントを書き出す」で作成した JSON をチャットで共有します。AI は合意した内容を「決定事項」に記録し、次の質問を「議論事項」に追加します。
4. 相談がまとまったら、必要に応じて「このボードの設計で実装して」のように、ボードの決定事項を使って次の作業を依頼します。

## スキルを更新する

Codex と Claude Code では、次のコマンドでプラグインを更新します。更新後は新しいセッションで使います。Claude にスキル ZIP をアップロードして使う場合は、最新版のスキル ZIP をアップロードします。

| 利用環境 | 更新コマンド |
| --- | --- |
| Codex | `codex plugin marketplace upgrade ai-dialogue-board` |
| Claude Code | `claude plugin update ai-dialogue-board@ai-dialogue-board` |

## メンテナンスとリリース（リポジトリ管理者向け）

1. 共通の [SKILL.md](plugins/ai-dialogue-board/skills/ai-dialogue-board/SKILL.md) を修正します。
2. Mac と Windows それぞれでボードを作成し、HTML ファイルを PC ブラウザで直接開きます。目次から各セクションへの移動、回答とコメントの保存、再読み込み後の復元、「コピー」と「コメントを書き出す」の動作を確認します。
3. Python 3.10 以降でリリース準備コマンドを実行します。バージョンを指定すると、Codex と Claude のプラグインのバージョンをそろえます。バージョンを省略すると、現在のバージョンを使います。`Claude skill ZIP` に、Claude に直接アップロードできるスキル ZIP のパスが表示されます。
4. スキルとプラグイン設定の変更をデフォルトブランチに反映します。スキル ZIP も配布する場合は、同じコミットにタグを付け、GitHub Release にスキル ZIP を添付します。

```powershell
# Windows
py -3 scripts/prepare_release.py 0.1.1
```

```sh
# macOS
python3 scripts/prepare_release.py 0.1.1
```

[Codex のマーケットプレイス仕様](https://developers.openai.com/plugins/build/plugins) · [Claude Code のリリース手順](https://code.claude.com/docs/en/plugins/host-marketplace#release-a-new-version)

## ライセンス

[MIT License](LICENSE) で公開しています。
