# ComfyUI Normalize Lines

[English](#english) | [日本語](#日本語)

<img width="726" height="278" alt="image" src="https://github.com/user-attachments/assets/50020a80-474f-4dd9-8b66-06b5794a00bc" />


## English

`ComfyUI Normalize Lines` is a custom node that cleans and normalizes text before it is passed to CLIP or another text-processing node.

### Features

- Convert line breaks to spaces, or limit consecutive line breaks
- Normalize CRLF and CR line endings to LF
- Collapse repeated spaces and commas
- Remove `#`, `//`, and `/* ... */` comments
- Preserve escaped comment markers
- Trim whitespace from both ends of the result

### Installation

Open a terminal in your ComfyUI `custom_nodes` directory and run:

```bash
git clone https://github.com/palealloy2999-prog/ComfyUI-normalize-lines.git
```

Restart ComfyUI after installation.

### Usage

Add **Text Normalizer (CLIP Prep)** from the `strings` category, connect text to its input, and pass the normalized output to the next text-processing node.

### Inputs

| Input | Default | Description |
| --- | ---: | --- |
| `text` | — | Text to normalize |
| `newlines_to_space` | `false` | Replace every line break with a space |
| `max_consecutive_newlines` | `1` | Limit consecutive line breaks when `newlines_to_space` is off. `0` keeps all line breaks. |
| `normalize_crlf` | `true` | Convert CRLF and CR line endings to LF |
| `collapse_spaces` | `true` | Replace repeated spaces with one space |
| `collapse_commas` | `true` | Replace repeated commas with one comma |
| `strip_comments` | `true` | Remove comments and comment-only lines, preserving existing blank lines during this step |
| `strip_ends` | `true` | Remove whitespace at the beginning and end |

To keep one blank line between paragraphs, set `newlines_to_space` to `false` and `max_consecutive_newlines` to `2`. Set `normalize_crlf` to `false` to keep the original line endings.

### Comment syntax

When `strip_comments` is enabled, the node removes:

```text
# Full-line comment
prompt text // End-of-line comment
prompt /* Block comment */ text
```

A `//` marker starts a comment at the beginning of a line or when preceded by whitespace, a comma, or a semicolon. This allows text such as `https://example.com` to remain unchanged. A `#` marker is treated as a comment only when it is the first non-whitespace character on a line.

Escape a marker with a backslash when it should remain in the output:

```text
\#  -> #
\// -> //
\/* -> /*
\*/ -> */
\\  -> \
```

### Example

Input:

```text
portrait,  soft light,,
# notes for this prompt
cinematic // remove this note
```

With the default settings, the output is:

```text
portrait, soft light,
cinematic
```

---

## 日本語

`ComfyUI Normalize Lines` は、CLIP などのテキスト処理ノードへ渡す前に、テキストを整理・正規化するための ComfyUI カスタムノードです。

### 機能

- 改行をスペースに変換、または連続する改行数を制限
- CRLF／CR の改行コードを LF に統一
- 連続するスペースやカンマを圧縮
- `#`、`//`、`/* ... */` 形式のコメントを削除
- エスケープしたコメント記号を保持
- 結果の先頭と末尾にある空白を削除

### インストール

ComfyUI の `custom_nodes` ディレクトリでターミナルを開き、次のコマンドを実行します。

```bash
git clone https://github.com/palealloy2999-prog/ComfyUI-normalize-lines.git
```

インストール後、ComfyUI を再起動してください。

### 使い方

`strings` カテゴリから **Text Normalizer (CLIP Prep)** を追加し、入力へテキストを接続します。正規化された出力を、次のテキスト処理ノードへ接続してください。

### 入力

| 入力 | 初期値 | 説明 |
| --- | ---: | --- |
| `text` | — | 正規化するテキスト |
| `newlines_to_space` | `false` | すべての改行をスペースに置換 |
| `max_consecutive_newlines` | `1` | `newlines_to_space` が無効なときに残す連続改行の最大数。`0` は無制限 |
| `normalize_crlf` | `true` | CRLF／CR の改行コードを LF に変換 |
| `collapse_spaces` | `true` | 連続するスペースを1個に圧縮 |
| `collapse_commas` | `true` | 連続するカンマを1個に圧縮 |
| `strip_comments` | `true` | コメントとコメントだけの行を削除。この処理では元の空行を保持 |
| `strip_ends` | `true` | 先頭と末尾の空白を削除 |

段落間の空行を1行残すには、`newlines_to_space` を `false`、`max_consecutive_newlines` を `2` に設定します。元の改行コードも保持する場合は、`normalize_crlf` を `false` にします。

### コメント記法

`strip_comments` が有効な場合、次の形式のコメントを削除します。

```text
# 行全体のコメント
prompt text // 行末コメント
prompt /* ブロックコメント */ text
```

`//` は、行頭にある場合、または直前が空白・カンマ・セミコロンの場合にコメントとして扱われます。そのため、`https://example.com` のような文字列は保持されます。`#` は、行の最初の空白以外の文字である場合に限り、コメントとして扱われます。

出力にコメント記号を残したい場合は、バックスラッシュでエスケープします。

```text
\#  -> #
\// -> //
\/* -> /*
\*/ -> */
\\  -> \
```

### 使用例

入力:

```text
portrait,  soft light,,
# このプロンプト用のメモ
cinematic // このメモを削除
```

初期設定での出力:

```text
portrait, soft light,
cinematic
```
