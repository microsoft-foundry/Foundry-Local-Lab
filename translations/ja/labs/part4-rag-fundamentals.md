![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート4：Foundry LocalでRAGアプリケーションを構築する

## 概要

大規模言語モデルは強力ですが、学習データに含まれていた内容しか知りません。 **検索拡張生成 (RAG)** は、クエリ時に独自のドキュメント、データベース、ナレッジベースから関連するコンテキストを取得してモデルに与えることで、この問題を解決します。

このラボでは、 <strong>すべてデバイス上で</strong> Foundry Localを使用して実行する、完全なRAGパイプラインを構築します。クラウドサービスも、ベクトルデータベースも、埋め込みAPIも不要です。ローカル検索とローカルモデルだけを使用します。

## 学習目標

このラボを終えると、次のことができるようになります。

- RAGとは何か、AIアプリケーションでなぜ重要なのかを説明する
- テキストドキュメントからローカルナレッジベースを構築する
- 関連するコンテキストを見つける簡単な検索関数を実装する
- 取得した事実に基づいてモデルを応答させるシステムプロンプトを作成する
- Retrieve → Augment → Generateのパイプライン全体をデバイス上で実行する
- シンプルなキーワード検索とベクトル検索のトレードオフを理解する

---

## 前提条件

- 次を完了していること： [パート3：Foundry Local SDKとOpenAIの使用](part3-sdk-and-apis.md)
- Foundry Local CLIがインストールされ、 `phi-3.5-mini` モデルがダウンロードされていること

---

## 概念：RAGとは？

RAGを使用しない場合、LLMは学習データに基づいてしか回答できません。その情報は古かったり、不完全だったり、非公開の情報が含まれていなかったりする可能性があります。

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

RAGでは、まず関連するドキュメントを <strong>検索し</strong> そのコンテキストでプロンプトを **拡張してから、** 回答を <strong>生成</strong> します。

![RAGパイプライン](../../../translated_images/ja/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

重要なポイント： **モデル自体が答えを「知っている」必要はなく、適切なドキュメントを読めばよいのです.**

---

## ラボの演習

### 演習1：ナレッジベースを理解する

使用する言語のRAGサンプルを開き、ナレッジベースを確認します。

<details>
<summary><b>🐍 Python： <code>python/foundry-local-rag.py</code></b></summary>

ナレッジベースは、 `title` と `content` のフィールドを持つ辞書のシンプルなリストです。

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

各エントリは知識の「チャンク」、つまり特定のトピックに関する焦点を絞った情報のまとまりを表します。

</details>

<details>
<summary><b>📘 JavaScript： <code>javascript/foundry-local-rag.mjs</code></b></summary>

ナレッジベースでは、オブジェクトの配列として同じ構造を使用します。

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#：#: <code>csharp/RagPipeline.cs</code></b></summary>

ナレッジベースでは、名前付きタプルのリストを使用します。

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> <strong>実際のアプリケーションでは</strong>, ナレッジベースは、ディスク上のファイル、データベース、検索インデックス、APIなどから取得します。このラボでは、シンプルにするため、メモリ内リストを使用します。

---

### 演習2：検索関数を理解する

検索ステップでは、ユーザーの質問に最も関連するチャンクを見つけます。この例では、 <strong>キーワードの重複</strong> を利用し、クエリ内の単語が各チャンクにいくつ含まれているかを数えます。

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C##</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**仕組み:**
1. クエリを個々の単語に分割する
2. 各ナレッジチャンクについて、クエリ内の単語がそのチャンクにいくつ含まれているかを数える
3. 重複スコアで並べ替える (高い順に)
4. 関連度が最も高い上位k件のチャンクを返す

> **トレードオフ:** キーワードの重複はシンプルですが、限界があります。同義語や意味を理解できません。本番環境のRAGシステムでは通常、 <strong>埋め込みベクトル</strong> と <strong>ベクトルデータベース</strong> を使って意味検索を行います。ただし、キーワードの重複は優れた出発点であり、追加の依存関係も必要ありません。

---

### 演習3：拡張プロンプトを理解する

取得したコンテキストは、モデルに送信する前に <strong>システムプロンプト</strong> に挿入されます。

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

主な設計上の判断：
- **"提供された情報のみ"** — コンテキストにない事実をモデルが捏造するのを防ぐ
- **"コンテキストに十分な情報がない場合は、その旨を伝える"** — 正直に「わかりません」と回答するよう促す
- コンテキストはシステムメッセージに配置されるため、すべての応答に影響します

---

### 演習4：RAGパイプラインを実行する

サンプル全体を実行します。

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C##:**
```bash
cd csharp
dotnet run rag
```

次の3つが出力されます。
1. <strong>質問</strong> — 質問内容
2. <strong>取得したコンテキスト</strong> — ナレッジベースから選択されたチャンク
3. <strong>回答</strong> — そのコンテキストのみを使用してモデルが生成したもの

出力例：
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

モデルの回答が、取得したコンテキストに <strong>基づいている</strong> ことに注目してください。ナレッジベースのドキュメントにある事実だけに言及しています。

---

### 演習5：試して拡張する

理解を深めるため、次の変更を試してみましょう。

1. <strong>質問を変更する</strong> — ナレッジベースにある内容と、ない内容の両方を尋ねます。
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   回答がコンテキストにない場合、モデルは正しく「わかりません」と答えますか？

2. <strong>新しいナレッジチャンクを追加する</strong> — に新しいエントリを追加します `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   もう一度、価格について質問します。

3. **を変更する `top_k`** — 取得するチャンク数を増減します。
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   コンテキストの量は回答の品質にどのような影響を与えますか？

4. <strong>根拠付けの指示を削除する</strong> — システムプロンプトを「あなたは親切なアシスタントです。」だけに変更し、モデルが事実を捏造し始めるか確認します。

---

## 詳細解説：デバイス上のパフォーマンスに向けたRAGの最適化

デバイス上でRAGを実行すると、クラウドにはない制約が生じます。限られたRAM、専用GPUがない環境、 (CPU/やNPUでの実行)、小さなモデルコンテキストウィンドウなどです。以下の設計上の判断は、こうした制約に直接対応するもので、Foundry Localで構築された本番運用に近いローカルRAGアプリケーションのパターンに基づいています。

### チャンク分割戦略：固定サイズのスライディングウィンドウ

チャンク分割、つまりドキュメントを複数の断片に分割する方法は、RAGシステムで最も大きな影響を与える判断の一つです。デバイス上で使う場合は、 <strong>重複を持たせた固定サイズのスライディングウィンドウ</strong> を出発点として推奨します。

| パラメーター | 推奨値 | 理由 |
|-----------|------------------|-----|
| <strong>チャンクサイズ</strong> | ~200トークン | 取得したコンテキストをコンパクトに保ち、Phi-3.5 Miniのコンテキストウィンドウにシステムプロンプト、会話履歴、生成出力のための余地を残します |
| <strong>重複</strong> | ~25トークン (12.5%) | チャンク境界での情報損失を防ぎます。手順や段階的な指示では特に重要です |
| <strong>トークン化</strong> | 空白で分割 | 依存関係はゼロで、トークナイザーライブラリも不要です。計算リソースをすべてLLMに回せます |

重複はスライディングウィンドウのように機能します。新しいチャンクは、前のチャンクの終わりより25トークン前から始まるため、チャンク境界をまたぐ文は両方のチャンクに含まれます。

> **他の戦略を使わない理由?**
> - <strong>文単位の分割</strong> ではチャンクサイズが予測できません。安全手順の中には非常に長い一文で構成され、うまく分割できないものもあります
> - <strong>セクションを考慮した分割</strong> (で `##` 見出し) ごとに分けると、チャンクサイズに大きなばらつきが生じます。小さすぎるものもあれば、モデルのコンテキストウィンドウには大きすぎるものもあります
> - <strong>意味に基づくチャンク分割</strong> (埋め込みベースのトピック検出) は検索品質が最も高くなりますが、Phi-3.5 Miniと並行して2つ目のモデルをメモリに保持する必要があります。共有メモリが8～16 GBのハードウェアではリスクがあります

### 検索の向上：TF-IDFベクトル

このラボのキーワード重複方式は機能しますが、埋め込みモデルを追加せずに検索を改善したい場合は、 **TF-IDF (Term Frequency-Inverse Document Frequency（単語頻度-逆文書頻度）)** が優れた中間的な選択肢です。

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDFは、各単語がそのチャンク内でどれほど重要かに基づいて、各チャンクを数値ベクトルに変換します <em>すべてのチャンクと比較して</em>. クエリ時には、質問を同じ方法でベクトル化し、コサイン類似度を使って比較します。SQLiteと純粋なJavaScript、/またはPythonで実装でき、ベクトルデータベースも埋め込みAPIも必要ありません。

> **パフォーマンス:** 固定サイズのチャンクに対するTF-IDFのコサイン類似度検索は、通常、 **~検索に1ms**, かかるのに対して、 ~埋め込みモデルで各クエリをエンコードすると100～500msかかります。20件以上のドキュメントも、1秒未満でチャンク分割とインデックス作成が可能です。

### Edge/制約のあるデバイス向けコンパクトモード

非常に制約の厳しいハードウェアで実行する場合 (古いノートPC、タブレット、現場用デバイスなど)、次の3つの設定を小さくしてリソース使用量を削減できます。

| 設定 | 標準モード | Edge/コンパクトモード |
|---------|--------------|-------------------|
| <strong>システムプロンプト</strong> | ~300トークン | ~80トークン |
| <strong>最大出力トークン数</strong> | 1024 | 512 |
| **取得するチャンク数 (上位k件)** | 5 | 3 |

取得するチャンク数を減らすと、モデルが処理するコンテキストが少なくなり、レイテンシとメモリ負荷が低減します。システムプロンプトを短くすれば、コンテキストウィンドウを実際の回答に多く割り当てられます。コンテキストウィンドウのトークン一つひとつが重要なデバイスでは、このトレードオフに価値があります。

### メモリ内のモデルを1つにする

デバイス上でRAGを行ううえで最も重要な原則の一つは、 **読み込むモデルを1つだけにする**. 検索に埋め込みモデルを使用し、 *、* 生成に言語モデルを使うと、限られたNPUや/RAMのリソースを2つのモデルで分け合うことになります。キーワード重複やTF-IDFのような軽量な検索方法なら、 (キーワード重複やTF-IDF) この問題を完全に回避できます。

- LLMとメモリを奪い合う埋め込みモデルが不要
- コールドスタートが高速—読み込むモデルは1つだけ
- メモリ使用量が予測可能—LLMが利用可能なリソースをすべて使える
- RAMがわずか8 GBのマシンでも動作

### ローカルベクトルストアとしてのSQLite

小規模から中規模のドキュメントコレクションでは (数百から数千程度のチャンク), **SQLiteは十分に高速で、** 総当たりのコサイン類似度検索ができ、インフラも不要です。

- 単一の `.db` ディスク上のファイル—サーバープロセスも設定も不要
- 主要な言語ランタイムに標準で付属 (Python `sqlite3`、Node.js `better-sqlite3`、.NET `Microsoft.Data.Sqlite`)
- ドキュメントのチャンクとTF-IDFベクトルを1つのテーブルに保存
- この規模では、Pinecone、Qdrant、Chroma、FAISSは不要

### パフォーマンスのまとめ

これらの設計上の選択により、一般向けハードウェアでも応答性の高いRAGを実現できます。

| 指標 | デバイス上のパフォーマンス |
|--------|----------------------|
| <strong>検索レイテンシ</strong> | ~1ms (TF-IDFの場合) から ~5ms (キーワード重複の場合) |
| <strong>取り込み速度</strong> | 20件のドキュメントをチャンク分割し、インデックス化するのに < 1秒 |
| <strong>メモリ内のモデル</strong> | 1 (LLMのみ—埋め込みモデルなし) |
| <strong>ストレージの追加容量</strong> | < SQLite内のチャンクとベクトルで1 MB |
| <strong>コールドスタート</strong> | モデルを1つ読み込むだけで、埋め込みランタイムの起動は不要 |
| <strong>最低限必要なハードウェア</strong> | RAM 8 GB、CPUのみ (GPUは不要) |

> **アップグレードを検討する場合:** 長文のドキュメントが数百件に増えたり、複数のコンテンツタイプ (表、コード、文章)が混在したり、クエリの意味理解が必要になったりした場合は、埋め込みモデルの追加とベクトル類似度検索への切り替えを検討してください。焦点を絞ったドキュメント群を使うほとんどのデバイス上の用途では、TF-IDFとSQLiteにより、リソース使用量を最小限に抑えながら優れた結果を得られます。

---

## 重要な概念

| 概念 | 説明 |
|---------|-------------|
| <strong>検索</strong> | ユーザーのクエリに基づいて、ナレッジベースから関連ドキュメントを見つけること |
| <strong>拡張</strong> | 取得したドキュメントをコンテキストとしてプロンプトに挿入すること |
| <strong>生成</strong> | LLMが、与えられたコンテキストに基づいて回答を生成すること |
| <strong>チャンク分割</strong> | 大きなドキュメントを、焦点を絞った小さな断片に分割すること |
| <strong>根拠付け</strong> | モデルが与えられたコンテキストのみを使用するよう制限すること (これによりハルシネーションを減らせます) |
| **上位k件** | 検索する関連度の高いチャンクの件数 |

---

## 本番環境のRAGとこのラボの比較

| 項目 | このラボ | デバイス向けに最適化 | クラウドの本番環境 |
|--------|----------|--------------------|-----------------|
| <strong>ナレッジベース</strong> | メモリ内リスト | ディスク上のファイル、SQLite | データベース、検索インデックス |
| <strong>検索</strong> | キーワード重複 | TF-IDFとコサイン類似度 | ベクトル埋め込みと類似度検索 |
| <strong>埋め込み</strong> | 不要 | 不要—TF-IDFベクトルを使用 | 埋め込みモデル (ローカルまたはクラウド) |
| <strong>ベクトルストア</strong> | 不要 | SQLite (単一 `.db` ファイル) | FAISS、Chroma、Azure AI Searchなど |
| <strong>チャンク分割</strong> | 手動 | 固定サイズのスライディングウィンドウ (~200トークン、25トークンの重複) | 意味ベースまたは再帰的なチャンク分割 |
| <strong>メモリ内のモデル</strong> | 1 (LLM) | 1 (LLM) | 2+ (埋め込みモデルとLLM) |
| <strong>検索レイテンシ</strong> | ~5ms | ~1ms | ~100～500ms |
| <strong>規模</strong> | 5件のドキュメント | 数百件のドキュメント | 数百万件のドキュメント |

ここで学ぶパターン、つまり (検索、拡張、生成) は、どのような規模でも同じです。検索方法は改善されますが、全体的なアーキテクチャは変わりません。中央の列は、軽量な手法を使ってデバイス上で実現できることを示しています。多くの場合、クラウド規模の処理能力と引き換えに、プライバシー、オフラインでの利用、外部サービスへのレイテンシゼロを得られるため、ローカルアプリケーションに最適なバランスです。

---

## 重要なポイント

| 概念 | 学んだこと |
|---------|------------------|
| RAGパターン | 検索 + 拡張 + 生成：モデルに適切なコンテキストを与えれば、データに関する質問に回答できます |
| オンデバイス | クラウドAPIもベクトルデータベースのサブスクリプションも不要で、すべてローカルで実行できます |
| グラウンディングの指示 | ハルシネーションを防ぐには、システムプロンプトによる制約が重要です |
| キーワードの一致 | 検索を始めるための、シンプルながら効果的な方法 |
| TF-IDF + SQLite | 埋め込みモデルを使わず、検索を1ms未満に保てる軽量なアップグレード方法 |
| メモリ上のモデルは1つ | リソースに制約のあるハードウェアでは、LLMと同時に埋め込みモデルを読み込まないようにします |
| チャンクサイズ | 重複部分を設けた約200トークンのチャンクにすると、検索精度とコンテキストウィンドウの効率のバランスが取れます |
| エッジ/コンパクトモード | リソースが非常に限られたデバイスでは、チャンク数を減らし、プロンプトを短くします |
| 汎用的なパターン | 同じRAGアーキテクチャを、ドキュメント、データベース、API、Wikiなど、あらゆるデータソースに適用できます |

> **オンデバイスRAGアプリケーション全体を見てみたいですか?** 詳しくは [Gas Field Local RAG](https://github.com/leestott/local-rag)をご覧ください。Foundry LocalとPhi-3.5 Miniで構築された、実運用を想定したオフラインRAGエージェントです。実際のドキュメントセットを使って、こうした最適化パターンを紹介します。

---

## 次のステップ

続いて [第5部：AIエージェントの構築](part5-single-agents.md) に進み、Microsoft Agent Frameworkを使って、ペルソナ、指示、複数ターンの会話を備えたインテリジェントエージェントを構築する方法を学びましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->