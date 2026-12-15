# AGENTS.md

## AI が関与したコミット

- AI が `git commit` を実行するときは、件名を `[AI] ` で始める。
- AI が変更内容の作成に関与した場合は、コミットメッセージの末尾に `Assisted-by: Codex` や `Assisted-by: Claude Code` のように、実際に使用したツール名を記載する。件名や本文と `Assisted-by:` の間には空行を 1 行入れる。
- 使用したモデル名を確認できる場合は、`Assisted-by: Codex (GPT-6.2 Sol)` のようにツール名の後に括弧で記載する。モデル名が不明な場合は、`Assisted-by: Codex` のようにツール名だけを記載する。
