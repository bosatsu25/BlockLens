# BlockLens

今回の独自発光境界（NewGlowingOres参考）は、18種のバニラ鉱石の個別強調表示と連動します。オリジナル画像・OptiFine CTMは同梱せず、透過PNGと6面カリングモデルを独自生成します。独立した既定OFFの「鉱石境界の接続」で、同じ固定立方体モデルの内側境界を取り除けます。対応しない形状は個別の境界を維持します。[接続仕様と検証範囲](knowledge/current/native-connected-ore-plan.md)を参照してください。

<p align="center">
  <img src="common/src/main/resources/assets/blocklens/icon.png" alt="BlockLens icon" width="192">
</p>

[English](README.md) | **日本語**

BlockLensは、Minecraft Java Edition向けの**クライアント専用ビジュアル検査MOD**です。ブロックの向き・状態、資源、細かな形状、ネザーの素材を見分けやすくする61機能を、それぞれ独立して設定できます。[現在の全機能一覧](knowledge/current/features.md)を参照してください。

向き・状態の機能は、現在のテクスチャの上に独自生成の目印を描きます。彩釉テラコッタは6面すべてに矢印、原木・木・フロッグライトは軸の色のレールと枠、ハーフブロックは元パックと同じ面に枠を表示します。[情報パリティの仕様](knowledge/current/pack-information-parity.md)を参照してください。

設計上の目的は、**raw assetのbyte-for-byte同梱ではなく、source/function parity（元ソースが持つ有用な機能の完全再現）**です。複数のblockstate/model/textureが1つの論理機能を表している場合、BlockLensではそれをcompiled target catalog、semantic state、boundedなprocedural renderingへ圧縮します。

> **現行実装:** BlockLens **0.4系**（最新パッチは[GitHub Releases](https://github.com/bosatsu25/BlockLens/releases/latest)）はMinecraft **26.1.2** / **26.2** / **26.3**向けに**独立設定可能な61機能**、ワールドアナライザー、表示フィルター、建築支援、鉱石拡張、Mod MenuおよびSodium連携を提供します。
>
> **歴史的release:** BlockLens **v0.1.0** は変更しない参照パック 37機能のrelease baselineです。P0は当時の**100 KiB**制限の下でv0.2.0として公開され、**328 capability-to-target bindings / 322 unique block targets**へ拡張しました。v0.2.2でMod Menu設定入口を追加しました。現行の開発・公開上限は、2026-10-27の指定により**250 KiB / 256,000 B**です（200 KiBから引き上げ）。

「資源」には**一括OFF**（資源22項目すべてOFF）と**黒曜石2種ON**（黒曜石・泣く黒曜石だけON、ほかの設定は維持）もあります。編集内容だけを変更するため、**適用**で保存・反映してください。

> **現行カタログ:** 独立設定可能な61機能。[公開済みJAR一覧](https://github.com/bosatsu25/BlockLens/releases)から対象版を選べます。古代の残骸アナライズとMasa/Litematica設計図比較は廃止済みです。source reference由来の37機能は維持し、公開済みv0.3.0には変更を加えません。

初期状態では無効の「地形の簡略表示」は、対象となるバニラの地形を不透明な暗灰色に、草・茂みを疎な形に表示します。ドリップリーフ・ツタ・鍾乳石・落ち葉の状態別形状を保ち、外部パックの定義を優先します。ワールドの状態・当たり判定・遮蔽は変更しません。[実装と検証計画](knowledge/current/native-simplified-terrain-plan.md)を参照してください。

## Minecraft 3バージョンと画面上のUI自動テスト

公開済みv0.4.1は、26.3／BBE 1.3.9+mc26.3／Sodium 0.9.2+mc26.3の組み合わせで、閉じた通常チェストが保存・適用だけで白くなるよう修正します。最適化は有効なままです。trapped／ender／copper／Christmasの素材は置換しません。検証したCele構成にはIris 1.11.7とContinuity 3.0.1（シェーダーOFF）を含みます。BBEとシェーダーONの併用は未確認です。更新時は対応するBlockLens JARを1個だけ入れ、設定を保持してください。公開には同一コミットの通常3版・シェーダー／バックエンド・BBE／Celeの全CI成功を要求します。[正確な対応範囲](knowledge/current/cele-bbe-compatibility.md)を参照してください。

現行版は **26.1.2 / 26.2 / 26.3** を対象とし、独立設定可能な61機能と元の37機能の基準を維持します。表示設定、4つの解析機能、2つの表示フィルター、3つの建築支援は共通の保存・破棄操作で設定できます。Java 25、Fabric Loader **0.19.5以上**、各版に合ったFabric APIが必要です。PR #40の設定画面再設計はマージ済みです。3版の検証結果はPRの最新コミットに対応するCIで確認してください。公開済みv0.4.0も3版に対応しています。

Windowsで実際のMinecraft画面のUI自動テストを見るには、Java 25とGradle 9.5.1を用意し、`./scripts/run-ui-tests.ps1`（3版すべて）または `./scripts/run-ui-tests.ps1 -Version 26.3` を実行します。ビルドした配布用JARで実クライアントを順番に開き、クラスのロード元を確認してテスト後に終了し、失敗時は停止します。CIでは各版10枚の設定画面画像に加え、描画・JARの検証結果を残します。[正確な依存関係と検証状況](knowledge/current/minecraft-26-3.md)を参照してください。

解析機能は、条件を満たす読み込み済みの溶岩源・ビーコンや避雷針の範囲・実際に届いた村人の職業場所メモリを表示します。4機能とも初期設定は無効です。半径・マーカー数・最小更新間隔を調整でき、保存・破棄の編集内容を共有します。未読み込みチャンクは走査せず、密集時は複数tickかかり、職業場所メモリが届かない場合は線を推測しません。[正確な動作と処理上限](knowledge/current/world-analyzers.md)を参照してください。

2つの表示フィルターはブロックとエンティティの種類IDを独立した許可・除外リストで指定します。初期設定は無効で、自分のプレイヤー、流体、物理状態、固体の遮蔽を維持します。リスト編集も親画面の保存・破棄を共有します。[仕様と検証結果](knowledge/current/scene-filter.md)を参照してください。

新しい「ペールオークを白灰色に」は初期状態で無効です。バニラの木目と色付き金具を保ち、保存時に素材を再読み込みします。外部パックの素材を優先し、26.2／26.3の新しい看板素材にも対応します。[パレット仕様](knowledge/current/native-pack-palette-plan.md)を参照してください。

## 建築支援と鉱石拡張

「その他」で3つの建築支援を個別に有効にして、**適用**します。
ワールド内で各行の「開く」を押すか、初期状態では未割り当ての建築支援キーを設定して開きます。
照準先の状態、メインハンドの対応ブロックの配置予測、選択した基準との周辺比較を表示します。設置・破壊・独自パケット送信は行いません。

Masa系MODの直接連携や必須依存はありません。[建築支援の詳細](knowledge/current/builder-assist.md)を参照してください。

[鉱石拡張](knowledge/current/extension-compatibility.md)は、版を明示する登録APIと、固定した共通鉱石タグに対応します。
既存の資源設定と読み込み済みのモデルを使い、登録数・状態数を制限して保持します。
毎フレームのレジストリー走査は行いません。Shader・Vulkanを含む正確な試験条件と確認範囲は
[外部互換性](knowledge/current/external-compatibility.md)に記録します。

鉱石拡張と地形ブロックの表示フィルターには、対応するMinecraft版と一致する
**Sodium 0.9.2+mc26.1.2 / 0.9.2+mc26.2 / 0.9.2+mc26.3**用の
[任意の連携処理](knowledge/current/sodium-terrain-compatibility.md)もあります。
対象外の版ではこの連携を無効にします。固定したM3/M5のShader試験に加え、
鉱石とフィルター専用の実クライアント試験で表示・復元・実際のモデル出力を検証します。
この結果は指定した描画経路の証拠であり、60開発版機能すべてのShader対応を示すものではありません。

## 製品方針

**BlockLensが母艦です。** ChiseTweaksは移植元となる機能・設計アイデアの供給元であり、runtime dependencyにはしません。

```mermaid
flowchart TB
    BL[BlockLens Next]
    BL --> AM[参照パック baseline · 37 capabilities]
    BL --> CH[ChiseTweaks migration · P0-P5]

    AM --> D[Orientation / State · 13]
    AM --> R[Resource Highlight · 18]
    AM --> V[Visibility / Fine Geometry · 5]
    AM --> N[Nether Palette · 1]

    CH --> P0[P0 · visual overlap]
    CH --> P1[P1 · additional visual features]
    CH --> P2[P2 · comfort visuals]
    CH --> P3[P3 · bounded analyzers / overlays]
    CH --> P4[P4 · builder workflow]
    CH --> P5[P5 · compatibility / extensions]
```

完了済みP0はクローズ済みの **Issue #22** に記録しています。残りの移行は **#42と#34〜#38**、[`knowledge/current/chisetweaks-migration.md`](knowledge/current/chisetweaks-migration.md) で管理します。

## 参照パック raw-source parity

元々の狙いである、**参照パックの有効な生ソースに表現されている機能を全部BlockLensへ取り込む**、という方針は維持しています。ただし「全ファイルをそのままJARへコピーする」という意味ではありません。

最新のraw-source auditでは、M0で固定した証拠構造を再現できました。

- **RPO condition key: 37個**
- supplied archive内の `.rpo` sidecar: **337個**
- 実際に存在するbase fileをgateするsidecar: **336個**
- 337個目は `pale_oak_slab.rpo` という孤立した重複sidecarで、38番目の機能ではない
- non-RPO Minecraft asset: **4,196個**
- 有効なRPO rootから到達可能: **4,101個**
- unreachable/source-residue候補: **95個**
- BlockLens v0.1.0: **37 compiled capabilities / 323 capability-to-target bindings**

つまりraw sourceをそのまま持ち込むのではなく、論理的な機能へ圧縮しています。

```mermaid
flowchart LR
    RAW[参照パック raw source<br/>4,196 non-RPO assets] --> RPO[37 RPO capabilities]
    RPO --> CONTRACT[logical target + state contract]
    CONTRACT --> IDX[compiled target catalog]
    IDX --> SEM[SemanticState]
    SEM --> RENDER[bounded procedural rendering]
    RENDER --> JAR[BlockLens runtime<br/>約95-96 KiB]
```

### Source → Runtime グルーピング

| Source group | RPO keys | 元ソースの構造 | BlockLens v0.1.0の論理coverage |
| --- | ---: | --- | --- |
| Orientation / Decoration | 13 | blockstate + 大量のmodel/texture dependency | **254 block targets** |
| Resource Highlight | 18 | 独立した18 resource root | **18 block targets** |
| Outline / Visibility | 4 | texture/blockstate gate | Blue Ice + **Dead Coral 20形態** + Powder Snow + Sculk Catalyst |
| String Tweaks | 1 | Tripwire blockstate + dependent geometry | **Tripwire** |
| Nether Tweaks | 1 | **33 textures + 1 model** | **27 Nether block targets** |

特に次の2つは「ファイル数とBlock数が一致しない＝抜け」ではありません。

- **Dead Coral:** source側は15 texture gateですが、wall-fanがfan textureを共有するため論理block形態は20。BlockLensは20形態すべてをtargetにしています。
- **Nether Tweaks:** 33 texture + Magma Block model 1個が、27個の論理block targetを表現しています。BlockLensでは元textureをそのまま積まず、その27 blockを直接targetにします。

37機能すべての詳細表は [`knowledge/current/source-raw-parity-audit.md`](knowledge/current/source-raw-parity-audit.md) に保存し、**Issue #24** で回帰防止まで追跡します。

## 安定版 v0.1.0 の37機能

```mermaid
flowchart TB
    BL[BlockLens v0.1.0 · 37 capabilities]
    BL --> D[Orientation / State · 13]
    BL --> R[Resource Highlight · 18]
    BL --> O[Visibility / Fine Geometry · 5]
    BL --> N[Nether Tweaks · 1]

    D --> D1[Anvil · Beehive · Campfire · Glazed Terracotta]
    D --> D2[Grindstone · Fence Gate · Froglight · Slabs]
    D --> D3[Stained Glass · Stairs · Trapdoor · Wood · Log]
    R --> R1[Obsidian · Ancient Debris]
    R --> R2[Diamond · Gold · Emerald · Coal · Iron · Copper · Lapis · Redstone]
    R --> R3[normal + deepslate variants]
    O --> O1[Blue Ice · Dead Coral · Powder Snow · Sculk Catalyst · String Tweaks]
```

元RPO presetで初期ONなのはBlue Ice / Dead Coral / Powder Snow / Sculk Catalyst / String Tweaksの5機能ですが、これはpresetであり、製品全体は37機能です。

## P0: ChiseTweaksのVisual重複領域を吸収

P0ではChiseTweaksのFeature frameworkを持ち込まず、既存BlockLens engineを拡張します。

### 新しい独立capability

- Crying Obsidian
- Nether Gold Ore
- Nether Quartz Ore

### 既存capabilityのtarget拡張

- String Tweaks → **Tripwire Hook** を追加
- Nether Tweaks → **Polished Basalt** を追加

最初の37 enum entry、bit位置、source/config key、defaultは固定したまま、新しいcapabilityだけを末尾へ追加します。

公開済みv0.2.0 contract:

- **40 capabilities**
- **328 capability-to-target bindings**
- **322 unique block targets**
- 公開JAR: 両Minecraft版とも **96,248 B**
- release時のcross-platform no-growth baseline: **96,257 B**
- release ceiling: **102,400 B / 100 KiB** のまま

P0はPR #23から`b440d43904e2a93236549efc571b7cc127622352`へmerge済みです。main CI **#270 / `34801429999`** とRelease **#31 / `34802548055`** が成功した後、v0.2.0を公開しました。

## Runtime Architecture

```mermaid
flowchart TD
    MC[Minecraft BlockState] --> VA[version固有state adapter]
    VA --> SS[common SemanticState]
    SS --> IDX[exact raw-ID capability index]
    IDX --> BAKE[model-bake classification]
    SS --> BAKE
    BAKE --> WRAP[unified wrapped BlockStateModel]
    WRAP --> MASK{担当capabilityがON?}
    MASK -- no --> BASE[active baked baseを直接emit]
    MASK -- yes --> CUE[BlockLens procedural cueを適用]
    CUE --> OUT[base model + visual information]
```

runtime原則:

- compiled catalog方式。reflection/classpath feature discoveryなし
- 通常visual機能でwhole-world target scanなし
- 毎frame registry scanなし
- semantic解釈はmodel bake時
- render hot pathはprimitive enabled-capability mask
- 担当機能がOFFならactive baked baseを直接emit
- immutable / bounded cue・instruction reuse
- repeated resource reloadでもretained-capability構造をboundedに維持
- client-only packaging、nested runtime dependency JARなし

#
## 添付リソースパックからのネイティブ機能プロファイル

元のリソースパックの画像・フォント・モデルをJAR内に再配布せず、使える挙動をBlockLensのネイティブ設定として追加しました。

- **NewGlowingOres:** 資源タブの「鉱石発光一括ON」で19種類の鉱石ハイライトを編集案として有効化します。個別設定も引き続き可能です。元パックのOptiFine CTM／境界ピクセル表現とは同一ではありません。
- **Small Handhelds:** 「手持ちアイテムの大きさ」→詳細に40%／40%／50%のプリセットを追加しました。一人称限定で、盾などの特例は既存仕様のままです。
- **Eater Clear:** 「ブロックの表示フィルター」→詳細に、元パックの無表示モデル196件を基にした登録済みブロックIDのプリセットを追加しました。11件の専用植物モデルは含めていません。物理的なブロック・衝突・遮蔽は変更しません。
- **LowOnFire / Chise:** 既存のLow Fire、白色コンクリート、白色チェストの機能を引き続き利用できます。ペールオークの独自画像などは取り込んでいません。

編集内容は、親画面の「保存・適用」で初めて有効になります。**プリセットだけでは対応する機能のON/OFFは切り替わりません。** 正確な対応範囲・未対応部分・元ファイルのハッシュは[ソース監査](knowledge/current/resourcepack-native-profiles.md)をご覧ください。

## 現在のsource hardening

現在のsource treeには、必須UI依存を追加しない**Bキー設定画面**と任意の**Mod Menu**入口があります。61設定を**向き・状態／資源／見やすさ／その他**に分類し、説明と独立した有効・無効の操作を表示します。**適用**は変更を保存・反映して画面に留まり、**保存して閉じる**は親画面へ戻ります。各タブのタイトル横にある**元パック37機能ON**で、元リソースパックの37機能を一度にONにできます（元パックも37機能すべてが初期値OFFで、BlockLensと同じです）。残すには**適用**を押してください。**変更を破棄**と**Esc**は最後の適用後の追加変更だけを破棄します。見やすさ9機能の初期値は無効です。既存の保存済み設定は保持します。[設定UIの操作と検証範囲](knowledge/current/settings-ui.md)を参照してください。再設計はPR #40でマージ済みです。添付6パックの2順序でのリソース解決と基本描画は3版の実クライアントで確認しています。各パックの全表示効果と元画面との画素単位の一致は未確認です。Shader・Vulkanの正確な試験結果は[今回の実装記録](knowledge/current/remaining-delivery.md)に記載します。

config readの上限、同期一時ファイル書き込みと対応filesystemでのatomic置換、immutable config publication、安全なlazy overlay publication、semantic enum/instructionの再利用、wrapped modelごとのdescriptor arrayの2本化は実装済みです。歴史的v0.2.1のlocal artifactは **101,877 B / 101,913 B**で、当時の上限は**102,400 B**でした。現在の3版ゲートはレビュー済み開発基準**256,000 B**と公開上限**256,000 B**を使います。OFF/default/全機能のM8測定は粗い回帰ガードであり、観測されたCI割り当て量のばらつきは[#43](https://github.com/bosatsu25/BlockLens/issues/43)で追跡します。

## Release

**v0.2.2** は歴史的な公開済み安定版です。対象コミットは`46ae5ccb1e60c92acd796acb0e2b10e740f9dcfc`です。

| Minecraft | 公開JAR | サイズ | SHA-256 |
| --- | --- | ---: | --- |
| 26.1.2 | `BlockLens-26.1.2-v0.2.2.jar` | **102,607 B** | `132312d74c1b160795a22a8dd1afa97c61eef3ced8b181c1b2eddc052f0a28e5` |
| 26.2 | `BlockLens-26.2-v0.2.2.jar` | **102,644 B** | `4e9dbf5bfb4971c7a30e8c69a37240b3637a35b0c25475e5cfdc584195e6f11f` |

カテゴリ設定画面の再設計と3版対応はmainへマージ済みで、[3版の実クライアント検証が成功](https://github.com/bosatsu25/BlockLens/actions/runs/38012153404)しています。公開済みv0.4.0は3版に対応し、v0.4.1は必須CIを通過して公開済みです。現行基準は開発時**256,000 B（250 KiB）**、公開上限**256,000 B（250 KiB）**、絶対上限**1,183,432 B**です。公開上限の余裕は成長目標ではありません。

**v0.2.0** はP0の歴史的リリース証拠として維持します。

| Minecraft | 公開JAR | サイズ | SHA-256 |
| --- | --- | ---: | --- |
| 26.1.2 | `BlockLens-26.1.2-v0.2.0.jar` | **96,248 B** | `c678c4c5955596db0a1e3064bc1301ad44bb88b6141243e88ca1cefe9973e98a` |
| 26.2 | `BlockLens-26.2-v0.2.0.jar` | **96,248 B** | `54b99d9b66a403195e28850dcfb165083007ee6cddb3521c36176d51af031105` |

release targetは`b440d43904e2a93236549efc571b7cc127622352`です。成功したmain CI **#270 / `34801429999`** のartifactをRelease **#31 / `34802548055`** が`SHA256SUMS.txt`とともに同じbyteのまま公開しました。

**v0.1.0** は37機能の歴史的baselineとして維持します。

| Minecraft | 公開JAR | サイズ | SHA-256 |
| --- | --- | ---: | --- |
| 26.1.2 | `BlockLens-26.1.2-v0.1.0.jar` | **95,332 B** | `191f579fe7d574c94614b611c01420fa6887684e2fabc597966515490f59d24b` |
| 26.2 | `BlockLens-26.2-v0.1.0.jar` | **95,333 B** | `3848de8a07836d829d12ab5ed09ee650d5e1bebd4e0249b254436dda9c5a54be` |

成功した`main` CI **#245 / `34768792311`**、commit `a4b63087004d687c3c8223d0d95c6c95fb2c5156`から生成され、Release run **#3 / `34769093202`** がCI検証済みJARと`SHA256SUMS.txt`をそのまま公開しました。

## 現行の対応環境（0.4系）

| 項目 | contract |
| --- | --- |
| Minecraft | **26.1.2** / **26.2** / **26.3**（版ごとに1つのJAR） |
| Loader | Fabric Loader **0.19.5以上** |
| Fabric API | 必須。**0.155.2+26.1.2** / **0.160.0+26.2** / **0.162.0+26.3** でbuild |
| Java | **25以上** |
| 動作側 | **Client only** |
| Server側BlockLens | 不要 |
| Shader・Vulkan・リソースパック | [Compatibility Scope](#compatibility-scope)を参照 |

## 公開済みv0.2.2の対応環境（歴史的記録）

| 項目 | v0.2.2時点の検証済みcontract |
| --- | --- |
| Minecraft | **26.1.2** / **26.2** |
| Loader | Fabric Loader **0.19.3以上** |
| Fabric API | **0.155.2+26.1.2** / **0.160.0+26.2** |
| Java | **25以上** |
| 動作側 | **Client only** |
| Server側BlockLens | 不要 |
| 検証済みrenderer path | default / **shader-OFF OpenGL** |
| Shader-ON | 現時点では対応を主張しない |
| Minecraft 26.2 Vulkan | experimental |

Issue [#31](https://github.com/bosatsu25/BlockLens/issues/31)（2026-10-10完了）でShader・描画バックエンドの試験と第三者パック・描画経路の対応範囲を定め、結果は[外部互換性](knowledge/current/external-compatibility.md)に記録しています。上記の歴史的なv0.2.2の確認範囲は変わりません。M5のコア実装を扱うIssue #5は完了済みです。

## 技術基盤

BlockLensのruntime自体は小さく保ちますが、開発・QA基盤は厳格です。

| レイヤー | 技術 | 役割 |
| --- | --- | --- |
| 言語 | **Java 25** | production code、semantic engine、adapter、test |
| Build | **Gradle 9.5.1** | multi-project build、deterministic artifact、verification |
| Minecraft開発 | **Fabric Loom 1.17.19** | mapping、development runtime、build integration |
| Loader | **Fabric Loader 0.19.5** | 現在の開発版のclient-side mod loading |
| Runtime API | **Fabric API** | Minecraft/Fabric hook、Client GameTest連携 |
| Unit / contract test | **JUnit Jupiter 5.14.4** | semantic/config/target/repository/release contract |
| Coverage | **JaCoCo 0.8.15** | line coverage gate |
| Mutation testing | **PIT 1.19.0** | mutation coverage / score / test strength |
| PIT JUnit adapter | **pitest-junit5-plugin 1.2.3** | JUnit 5 mutation execution |
| 実Client integration | **Fabric Client GameTest** | 実Minecraft起動/reload/render検証 |
| Headless graphics | **Xvfb / Ubuntu 24.04** | GitHub Actions上のframebuffer test |
| CI/CD | **GitHub Actions** | three-version quality/release pipeline |
| Artifact integrity | **SHA-256** | reproducibility、CI/Release byte identity |

Java compileでは`-Xlint:deprecation`、`-Xlint:unchecked`、**`-Werror`**を使用します。

品質gate:

- JaCoCo line coverage: **96%以上**
- PIT mutation coverage: **96%以上**
- PIT mutation score: **96%以上**
- PIT test strength: **96%以上**

## 実Client検証

3つのMinecraft versionで **Fabric Client GameTest** をXvfb上で実行します。config round-trip、resource reload、Overworld/Nether遷移、target/state mapping、全機能ON/OFF復元、rendered visual evidence、resource-pack preservation fixture、M8 performance/retention、model resolution、reproducible artifactまで検証対象です。

開発runtimeが37機能を超えても、元の参照パック 37機能は歴史的regression contractとして残します。

## 自動品質・Releaseパイプライン

```mermaid
flowchart TD
    EV[Pull request / mainへのpush] --> PLAN[plan: 検証範囲の判定]
    EV --> Q[common: JUnit + JaCoCo + PIT]
    PLAN -->|ドラフトPR / ドキュメントのみ| Q
    PLAN -->|レビュー可能なPR / 未検証のmain push / 手動実行| FULL[3版Client GameTest + shader/Vulkan/BBE/connected matrix]
    FULL --> VER[verified / full matrix]
    PLAN -->|検証済みPRと同じtreeのmainマージ| REUSE[そのPRの検証結果を再利用]
    PLAN -->|ドキュメント以外のmain push| RB[release JAR: 次の空きv0.4.N]
    VER --> REL[GitHub Release公開]
    REUSE --> REL
    RB --> REL
    REL --> CLEAN[古いReleaseのJARを削除]
```

mainへのマージごとに、最新のRelease以降にドキュメント以外の変更があればReleaseが自動で公開されます。バージョンは`gradle.properties`の`mod_version`系列で空いている最初のpatchです（例: v0.4.7の次はv0.4.8）。新しいminor系列を始めるときは`mod_version`を上げます。release JARは検証済みtreeをそのバージョンで再buildしたもので、同じpackaging auditとsize budgetを通ります。決定的buildのため、classは検証済みのものと同一です。マージ後のtreeが`verified / full matrix`に成功したPR headと同じなら、client matrixは再実行しません。ドラフトPRとドキュメントのみのPRはcommon gateだけを実行し、ドラフトを解除するとfull matrixが始まります。JARと`SHA256SUMS.txt`を持つのは最新のReleaseだけです。

## Artifact size history

- M8 icon追加前: **88,973 B**
- v0.1.0 icon込み安定baseline: **95,333 B**
- P0開発実測最大: **96,257 B**
- v0.1.0 baselineからP0の最大増加: **924 B**
- 歴史的v0.1.0 / P0のrelease budget: **100 KiB / 102,400 B**
- 現行のレビュー済み開発基準: **250 KiB / 256,000 B**（2026-10-27に200 KiBから引き上げ）
- 現行の製品公開上限: **250 KiB / 256,000 B**
- source-pack `<50%` absolute hard maximumも維持

容量削減のためにfunctional parity、test、compatibility evidence、安全gateを落とすことは禁止します。

## 導入方法

安定版の場合:

1. 対象Minecraft版のFabric Loaderを導入します。
2. 対応するFabric APIを導入します。
3. Java 25以上を使用します。
4. [最新のGitHub Release](https://github.com/bosatsu25/BlockLens/releases/latest)から26.1.2、26.2または26.3用JARを取得します。
5. JARをMinecraftの`mods`フォルダへ入れます。
6. clientを起動します。

BlockLensはclient-onlyなので、server側導入は不要です。

## Build / Verify

Gradle **9.5.1**をPATHに設定し、JAVA_HOMEにJava **25**を設定します。このリポジトリにはGradle Wrapperはありません。

```bash
gradle qualityGate
gradle ciGate
```

version別gate:

```bash
gradle :versions:mc26_1_2:build :versions:mc26_1_2:versionSmokeContract :versions:mc26_1_2:verifyRuntimeJarBudget
gradle :versions:mc26_2:build :versions:mc26_2:versionSmokeContract :versions:mc26_2:verifyRuntimeJarBudget
gradle :versions:mc26_3:build :versions:mc26_3:versionSmokeContract :versions:mc26_3:verifyRuntimeJarBudget
```

## Compatibility Scope

検証済みsupport範囲はevidenceに限定します。

- default / shader-OFF OpenGL: **検証済み**
- representative non-vanilla active resource-pack preservation: **fixtureで検証済み**
- 任意third-party resource pack: **全面保証しない**
- Iris/SodiumとComplementary Reimagined r5.9.3 LOW: **3版の固定した試験構成と各結果**を[外部互換性](knowledge/current/external-compatibility.md)に記録
- Minecraft 26.2 / 26.3 Vulkan（記録したMesaソフトウェアドライバー）: **M3/M5の指定表示を検証済み**。実機GPUの性能を示す測定ではありません
- Sodiumでの拡張鉱石と地形ブロックフィルター: **指定した3組だけで有効になる任意連携**。Shader OFF/ONの6構成で専用のモデル出力・画像試験を行います

最終開発コミットの通常CIと外部試験の結果は[実装記録](knowledge/current/remaining-delivery.md)と関連PR・Issueに記録します。提供された私有リソースパックの実クライアント試験はIssue #31で完了・検証済みです。

## Release / Redistribution Audit

runtime JARへ入れるのはBlockLens code/resourceとBlockLens所有assetです。CIはnested dependency JAR、local path、log、save、crash dump、secret/private-key marker、source RPO residue、retired runtime-policy bytecodeを拒否します。参照パックの元PNG/JSONは再配布しません。

## Engineering Graph Loop

```mermaid
flowchart LR
    D[DISCOVER] --> P[PLAN]
    P --> I[IMPLEMENT]
    I --> V[VERIFY]
    V --> R[SELF REVIEW]
    R --> K[DOCUMENT]
    K --> PR[PR]
    PR --> CI[CI]
    CI --> U[ISSUE UPDATE]
    U --> DONE([DONE])
    V -- fail --> X[DIAGNOSE]
    R -- defect --> X
    CI -- fail --> X
    X --> F[FIX]
    F --> V
```

## Project Documentation

- [`AGENTS.md`](AGENTS.md) — engineering rule
- [`knowledge/index.md`](knowledge/index.md) — knowledge index
- [`knowledge/current/product-spec.md`](knowledge/current/product-spec.md) — product contract
- [`knowledge/current/architecture.md`](knowledge/current/architecture.md) — architecture
- [`knowledge/current/source-raw-parity-audit.md`](knowledge/current/source-raw-parity-audit.md) — raw-source/RPO parity audit
- [`knowledge/current/chisetweaks-migration.md`](knowledge/current/chisetweaks-migration.md) — ChiseTweaks → BlockLens migration
- [`knowledge/current/quality-strategy.md`](knowledge/current/quality-strategy.md) — quality strategy
- [`knowledge/current/test-design-ctfl.md`](knowledge/current/test-design-ctfl.md) — テスト技法に基づくテスト設計（CTFL 第4章）
- [`knowledge/current/performance-strategy.md`](knowledge/current/performance-strategy.md) — performance strategy
- [`knowledge/current/m8-performance.md`](knowledge/current/m8-performance.md) — M8 evidence
- [`knowledge/current/release-readiness.md`](knowledge/current/release-readiness.md) — M9/release evidence
- [`knowledge/current/roadmap.md`](knowledge/current/roadmap.md) — roadmap
- [`knowledge/current/engineering-loop.md`](knowledge/current/engineering-loop.md) — Graph Loop

`knowledge/current/`を正本とし、READMEでは検証済みevidenceを超える主張をしません。

追加6機能と検証条件は[軽量ビジュアル・快適性機能](knowledge/current/lightweight-visuals.md)に記載しています。公開済みv0.2.2は従来の40機能を提供します。
