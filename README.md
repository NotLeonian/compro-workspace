# compro-workspace

My C++ workspace for competitive programming

## Installation

まず、uv 0.11.25 以上をインストールする（インストール済みの uv が古い場合はアップグレードする）。

`libraries/` の中身が空であれば、

```sh
git submodule update --init --recursive
```

を実行しておく。

このリポジトリのルートディレクトリで、

```sh
git pull
```

と

```sh
git submodule update --recursive
```

を実行する。

次に、もし `bits/stdc++.h` をプリコンパイルしていなければ

```sh
cd /usr/include/x86_64-linux-gnu/c++/11/bits (などの bits/stdc++.h が存在するディレクトリ)
sudo g++ -O3 -std=gnu++23 stdc++.h
cd (このリポジトリのルートディレクトリ)
```

を実行する（適切にディレクトリ名は読み替えること）。

次に、[libraries/precompile/precompile.hpp](libraries/precompile/precompile.hpp) をプリコンパイルしていない場合と、このリポジトリが ac-library の更新を反映した場合（および、libraries/precompile/precompile.hpp 自体が変更された場合）は

```sh
cd libraries/precompile
sudo g++ -O3 -std=gnu++23 -I ../ac-library ./precompile.hpp
cd ../..
```

を実行する。

そして、

```sh
./scripts/install-workspace.py (問題を解くワークスペースのルートディレクトリのパス)
```

を実行する。
既に存在するディレクトリもまだ存在していないディレクトリも指定できる。

> [!IMPORTANT]
> GCC を更新した場合、上の手順で `bits/stdc++.h` と `libraries/precompile/precompile.hpp` の両方を再プリコンパイルする。
> GCC のバージョン番号が同じでも、パッケージの更新でコンパイラの実行ファイルが変わると、以前に生成した `.gch` ファイルを使えなくなることがある。  
> インストール元に `libraries/precompile/precompile.hpp.gch` が存在する場合、インストーラはそのファイルをワークスペースにそのままコピーする。
> 既存のワークスペースを更新するには、再プリコンパイルしてから[同じパスを指定してインストーラをもう一度実行する](#このリポジトリの更新への追従)。
>
> 通常ビルド（`build`）では、`g++ -H` の出力で `.gch` ファイルのパスの前に付く記号を確認する。
> GCC がそのファイルを使用した場合は `!` が、無効と判断した場合は `x` が付く。
> `-Winvalid-pch` オプションが指定されているため、`x` が付いた場合は警告にその理由が表示される。
> `.gch` ファイルが存在しない場合、この警告は出ない。

なお、問題を解くワークスペースとしてこのリポジトリやその他 Git リポジトリの内部は指定できないようになっていることに注意。

> [!NOTE]
> 必須ではないオプションとして `--no-backup` または `--backup` がある。  
> これは `.python-version`、prepare.config.toml、template が既に存在する場合にそれらをバックアップするかを指定するオプションである。

> [!NOTE]
> インストーラは CPython 3.11 の仮想環境を uv のキャッシュ内に同期する。  
> 環境本体は uv のキャッシュに保存され、`.venv` は通常、現在選択されている環境へのリンクになる。
>
> 同じ Python インタープリタ用の環境がキャッシュ内に既にある場合、そこへ手動で追加したパッケージは `--inexact` により保持される。  
> 別実装や別バージョンの Python 環境は別々にキャッシュされるため、切り替え直したときに再利用できる。
>
> ただし、`centralized-project-envs` を使わずに実ディレクトリとして作成された `.venv` から初めてキャッシュ内の環境へ移行する場合、その `.venv` に手動で追加していたパッケージは引き継がれない。
>
> なお、インストール後に `uv sync --no-dev --python pypy3.11` を実行することで、PyPy と相性の悪い Mypy などを避けて環境を作成し、キャッシュすることができる。

その後、問題を解くワークスペースのルートで `oj-prepare` またはそのラッパー `./scripts/ojp` を実行できる。

コンテスト中に問題文や問題 ID を取得できない場合は、コンテストの URL と問題数を指定して、各問題の `main.cpp`、`naive.cpp`、`gen.py` を生成できる。

```sh
./scripts/ojp https://atcoder.jp/contests/abc400 --numbered 3
./scripts/ojp https://atcoder.jp/contests/abc400 --lettered 3
```

`--numbered 3` は `-n 3` や `--numbered=3` とも書ける。
`--lettered 3` は `-l 3` や `--lettered=3` とも書ける。
それぞれのディレクトリ名は、`--numbered` の場合 `1`、`2`、`3`、... となり、`--lettered` の場合 `a`、`b`、`c`、...、`z` となる。
`--numbered` の場合は 1 以上、`--lettered` の場合は 1 以上 26 以下の整数を指定する必要がある。
`--numbered` と `--lettered` を同時に指定することはできない。
上の例では、既定の設定で `problems/atcoder.jp/abc400/` の下に 3 個のディレクトリを作る。
問題文やサンプルの取得は省略し、標準入力の形式も解析しない。
再実行した場合は、既存のファイルを残して足りないファイルを生成する。

AtCoder のコンテストについては、URL の代わりに `--atcoder` とコンテスト ID を指定できる。
たとえば、`./scripts/ojp --atcoder abc400` は `./scripts/ojp https://atcoder.jp/contests/abc400` と同じように動作する。
`--atcoder abc400` は `-a abc400` や `--atcoder=abc400` とも書ける。
コンテスト ID には英数字、ハイフン、アンダースコアを使える。先頭にハイフンは使えない。
`--atcoder` オプションは `oj-prepare` 本来のオプションの間にも記述できる。
たとえば、`./scripts/ojp --verbose --atcoder abc400 --config-file prepare.toml` と書ける。
`./scripts/ojp --help` で使えるオプションを確認できる。

`--numbered` と `--lettered` は `--atcoder` とも併用できる。
たとえば、上の例は次のようにも書ける。

```sh
./scripts/ojp --atcoder abc400 --numbered 3
./scripts/ojp --atcoder abc400 --lettered 3
```

ショートオプションを使うと、同じコマンドを次のようにも書ける。

```sh
./scripts/ojp -a abc400 -n 3
./scripts/ojp -a abc400 -l 3
```

提出用の C++ ソースコードのテンプレートは生成 AI を使用して作成しているため、生成する `main.cpp` と `naive.cpp` の先頭に出典の URL を付ける。
URL は `https://github.com/NotLeonian/compro-workspace/blob/<コミットSHA>/templates/main.cpp` とし、
コミット SHA はインストール時のこのリポジトリの `HEAD` に固定する。
テンプレートを変更しても元の URL を付け、ライブラリを展開した後も残す。

> [!CAUTION]
> [.clang-format](.clang-format) と [libraries/precompile/.clang-format](libraries/precompile/.clang-format) は clang-format 20 で追加されたオプションを使用している。  
> 使用する clang-format のバージョンは 20 以上にすること。

## このリポジトリの更新への追従

同じパスに対して上の Installation を再度行えばよい。
`problems/` 内のファイルが削除されることはない。

ただし、独自に編集していた設定ファイルがあればそれは上書きされることに注意。

## ライブラリを展開して出典の URL を付ける

通常ビルドとデバッグビルドは `.vscode/bundle.py` を通して `oj-bundle` を実行する。
手動で実行する場合は、ワークスペースのルートで以下のコマンドを使う。

```sh
uv run python .vscode/bundle.py problems/example/main.cpp
uv run python .vscode/bundle.py problems/example/main.cpp -o submission.cpp
```

`-o` を省略すると、入力と同じディレクトリに `main.bundle.cpp` を生成する。
実際に展開したファイルのうち、出典のコミットに含まれるファイルの URL を、依存先も含めて出力の先頭にコメントとして一度ずつ記載する。
展開に失敗した場合や、URL を生成するために必要な記録を読み込めない場合は、非ゼロで終了し、既存の出力を上書きしない。

対象は以下の 4 ライブラリに固定し、この順序で `-I` を渡す。

| 配置先 | URL の基点 |
| --- | --- |
| `libraries/ei1333` | <https://github.com/ei1333/library> |
| `libraries/nyaan` | <https://github.com/NotLeonian/Nyaan-Library> |
| `libraries/suisen` | <https://github.com/NotLeonian/cp-library-cpp> |
| `libraries/niche-library` | <https://github.com/NotLeonian/NicheLibrary> |

URL は `https://github.com/<owner>/<repo>/blob/<コミットSHA>/<ファイルのパス>` とする。
`oj-bundle` と同じ展開処理を使い、各ファイルを読み込む際にパスを記録する。
同名のヘッダがある場合も、実際に読み込んだファイルのパスで区別する。
ACL、標準ライブラリ、`precompile.hpp` の `#include` は展開せずに残す。
4 ライブラリ以外のローカルヘッダは従来どおり展開するが、URL は自動で付けない。

ライブラリのファイルを変更・追加した場合も展開を続ける。
変更した既存ファイルには元の URL を付ける。
追加したファイルなど、出典のコミットに含まれないファイルには URL を付けない。

[AtCoder生成AI対策ルール（20261014版）](https://info.atcoder.jp/entry/llm-rules-ja)に対応するため、
コードの作成に生成 AI を利用したかどうかにかかわらず、対象のライブラリには URL を付ける。
使用するコミットは、コンテスト開始前に上記の公開リポジトリで閲覧できるようにしておく。
スクリプトは通常の展開ではネットワークに接続せず、公開された時期は判定しない。

## Tips

### 複数のライブラリの相対パスが衝突している場合

Luzhiled's Library と Nyaan's Library の `geometry/` カテゴリ内の一部のファイルなど、そのライブラリのルートディレクトリから見た相対パスが衝突しているファイルがある。

たとえば Nyaan's Library の geometry/circle.hpp を使用したい場合、

```c++
#include "geometry/circle.hpp"
```

とすると、このリポジトリのコンパイルオプションでは Luzhiled's Library が優先されてそちらの geometry/circle.hpp が include されてしまう。

このリポジトリの配置であれば、このような場合も絶対パスを使わずに

```c++
#include "../nyaan/geometry/circle.hpp"
```

のように相対パスの先頭に `../(ei1333|nyaan|suisen)` を追加すればよい。

## 開発者向け

### Python checks

Python ソースコードのフォーマットと静的検査には以下のコマンドを使用できる。

```sh
PYTHON_CHECK_PATHS=". .vscode/bundle.py .github/scripts/check_uv_lock_revision.py"
uv run ruff format $PYTHON_CHECK_PATHS
uv run ruff check $PYTHON_CHECK_PATHS
uv run pyright $PYTHON_CHECK_PATHS
uv run mypy $PYTHON_CHECK_PATHS
```

ライブラリの展開と出典の URL をテストするには、以下のコマンドを実行する。
テストには Git と g++ が必要で、外部のライブラリをダウンロードする必要はない。

```sh
uv run python -m unittest discover -s tests -v
```

`onlinejudge_template` と `onlinejudge_verify` は `py.typed` を提供していないため、テンプレートとライブラリの展開処理が使う API の型を `typings/` に定義している。
その API の使い方や依存先のバージョンを変更した場合は、型スタブと依存先の実装が一致していることを確認する。
インストーラは `typings/` もワークスペースにコピーする。

### uv.lock の更新方針

`uv.lock` のリビジョン番号は、バージョン番号が上がる場合を除いて下げないこと。
バージョン番号を下げる変更も認めない。

この方針に反する変更の場合、CI は失敗となる。

### C++ の開発ツール

次のコマンドで、clang-format, clang-tidy, clangd, clangd-tidy をインストールできる。

```sh
uv sync --locked --group dev
```

clang-format, clang-tidy, clangd のメジャーバージョンは 20 に統一する。
clangd-tidy は独自にバージョンが付けられている。
各ツールのバージョンは [pyproject.toml](pyproject.toml) と [uv.lock](uv.lock) で管理している。
C++ のコンパイラと標準ライブラリは別途用意すること。

clang-format は [.vscode/clang-format](.vscode/clang-format) を通して実行する。
通常ビルド、デバッグビルド、Bundle tests においてもこのラッパーを使用する。
実行時のディレクトリによらず、ラッパーを配置したワークスペースで uv が管理する仮想環境と `uv.lock` を使用する。

```sh
.vscode/clang-format --version
.vscode/clang-format -i -style=file templates/main.cpp
```

clang-tidy と clangd-tidy は、対象のファイルを指定して実行できる。
[compile_flags.txt](compile_flags.txt) に記載した C++23 などのオプションを使用する。

```sh
uv run --locked clang-tidy templates/main.cpp
uv run --locked clangd-tidy templates/main.cpp
```

clangd-tidy は clangd を使って診断を取得する。
clang-tidy の一部の検査と `--fix` には対応していないため、対応していない検査や自動修正には clang-tidy を使用すること。
エディタでも uv が管理する clangd を使うように設定すると、同じバージョンで診断を確認できる。
