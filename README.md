# Composition Director for GAME

A BepInEx plugin for **Honey Select 2 / Honey Select 2 Libido DX** that saves and restores
character placement, camera composition and FOV **per animation (position)**.

Honey Select 2 / Honey Select 2 Libido DX 向けの BepInEx プラグイン。
Hシーンにおける**キャラクター位置・カメラ構図・FOV を体位単位で保存／復元**します。

This plugin is the direct evolution of **Position Keeper**, which was released earlier.

このプラグインは、以前にリリースした **Position Keeper** の正統進化版です。

> **Version 0.16.5.0 (beta)** — usable, but see [Known limitations](#known-limitations--既知の制限).
> **v0.16.5.0（β版）** — 実用可能ですが [既知の制限](#known-limitations--既知の制限) を確認してください。

---

## Concept / コンセプト

**Record several favourite spots and camera angles for every animation on every map,
then flip between them at speed with a hotkey.**

**各マップで、体位ごとにお気に入りの立ち位置とカメラアングルを複数記録させ、
ホットキーで高速に切り替え呼び出しできるようにするプラグイン。**

That is the whole idea. Everything else in this plugin exists to make those two things —
recording and recalling — reliable enough to use without thinking about them.

やることはこれだけです。他の機能はすべて、この「記録する」「呼び出す」の2つを
意識せずに使える精度まで引き上げるために存在しています。

A set of angles for one animation is built once and then reused. Cycling through them
during play costs a single key or mouse button, so changing the shot stops being a
setup task and becomes part of how you play.

1つの体位に対するアングル一式は一度作れば使い回せます。再生中の切り替えはキーか
マウスボタン1つなので、構図の変更が「準備作業」ではなく操作の一部になります。

---

## What it does / 何ができるか

Framing a shot in an H scene is easy. Getting it back after you change position is not —
the game resets everything. This plugin remembers it for you.

Hシーンで構図を作るのは簡単ですが、体位を変えると全部リセットされます。
このプラグインはそれを覚えておいて、戻ってきたときに復元します。

It is especially useful on map MODs for the main game, where the per-animation placement
has often not been dialled in properly.

特に、体位ごとの座標設定がきちんと詰められていないゲーム本編用マップMODに
適用するととても有用です。

| Feature / 機能                | Saved per / 保存単位                                                          |
| --------------------------- | ------------------------------------------------------------------------- |
| **Position** / キャラクター位置     | animation × slot / 体位 × スロット                                              |
| **Camera** / カメラ構図 + FOV    | animation × position slot × camera slot / 体位 × Position スロット × Camera スロット |
| **BasisPos** / 基準位置         | map / マップ単位                                                               |

### How the data nests / データの入れ子構造

```
Map  マップ
   BasisPos 1 / 2 / 3 ...          Per map. Independent of the animation.
                                   マップ単位。体位とは無関係。
   Animation  体位 A
      Position 1                   Character placement
         Camera 1                  Composition + FOV
         Camera 2
         Camera 3
      Position 2
         Camera 1                  A different entry from A / Position 1 / Camera 1
         Camera 2                  体位A / Position 1 / Camera 1 とは別データ
   Animation  体位 B
      Position 1
         Camera 1
```

Read it downwards: a camera belongs to one position slot, and a position slot belongs
to one animation. The same slot number under a different parent is a different entry.

上から下へ読みます。Camera は1つの Position に属し、Position は1つの体位に属します。
**親が違えば、同じスロット番号でも別のデータ**です。

`BasisPos` sits outside that chain — it is stored per map and does not change with the
animation. It works as a bookmark for base coordinates.

`BasisPos` だけはこの連なりの外側にあり、マップ単位で保存されて体位では変わりません。基準座標のブックマーク機能、という扱いです。

Camera data is **subordinate to** position data: `Position 1 / Camera 1` and
`Position 2 / Camera 1` are entirely separate entries.

Camera は Position に従属します。`Position 1 - Camera 1` と `Position 2 - Camera 1` は別データです。

### Beyond simple save/restore / 単なる保存・復元にとどまらない機能

- **Camera follows the character.** Move her manually and the framing stays put —
  3-axis translation and Y rotation are both absorbed.
  **キャラ移動へのカメラ追従。** 手動で動かしても構図が保たれます。3軸移動とY軸回転の両方に対応。
- **A move pad for the characters.** One press picks both the operation and the speed, and it
  keeps working when the pointer reaches the edge of the screen.
  **キャラ座標操作パッド。** 押す場所1つで操作と速さを同時に選べ、カーソルが画面端に届いても動き続けます。
- **Camera sway.** A subtle handheld-style shake driven by the male character's motion.
  **カメラ揺動。** 男性キャラの動きに合わせた、控えめな手持ちカメラ風の揺れ。
- **Copy a whole camera set** from one position slot to another.
  **カメラ設定の一括コピー。** Position スロット間で設定をまとめて移植。
- **FOV persists** across position changes.
  **FOV の永続化。** 体位を変えても画角が維持されます。
- **Step forwards and backwards** through slots, from the panel or with hotkeys.
  Hotkeys can be combined with Shift / Ctrl / Alt.
  **スロットの送り／戻し。** パネルとホットキーの両方から。ホットキーは Shift / Ctrl / Alt と組み合わせられます。
- **A separate composition set per HS2 Custom Map Director config.**
  HS2 Custom Map Director is a plugin scheduled for a later release.
  **HS2 Custom Map Director の設定ごとに、別の構図セットを持てます。**
  HS2 Custom Map Director は後日リリース予定のプラグインです。

---

## Requirements / 動作環境

|                    |                                                                                                               |
| ------------------ | ------------------------------------------------------------------------------------------------------------- |
| Game / ゲーム         | Honey Select 2, Honey Select 2 Libido DX                                                                      |
| Runs in / 対象        | Main game and VR only — not Studio / 本編・VR 専用（スタジオでは動作しません）                                                 |
| Platform           | Unity 2018.4.11f1 base                                                                                        |
| BepInEx            | **5.4.23.5 (Mono x64)** — tested / 動作確認。Built against 5.4.23.2 / ビルドの参照は 5.4.23.2                              |
| Required / 必須       | Nothing besides BepInEx / BepInEx 以外は不要                                                                        |
| Bundled / 同梱        | None / なし                                                                                                     |
| Recommended / 推奨    | [ConfigurationManager](https://github.com/BepInEx/BepInEx.ConfigurationManager) (tested with 18.3 / 18.3 で確認) |
| Optional / 任意       | HS2 Custom Map Director — a plugin scheduled for a later release / 後日リリース予定のプラグイン                             |

BepInEx 5.4.22 has also been used successfully. ConfigurationManager is effectively required —
`01. General / Enable Plugin` defaults to `false` and has to be turned on before the plugin does
anything, and the other settings are easiest to change from it.

BepInEx 5.4.22 でも実績があります。**ConfigurationManager は実質必須**です。
`01. General / Enable Plugin` の既定値が `false` で、これを有効にしないとプラグインが動作せず、
他の設定もここから変えるのが手軽なためです。

---

## Installation / インストール

1. Copy the `BepInEx` folder from the archive into the game folder (the one containing
   `HoneySelect2.exe`). Everything lands in the right place. `README_CompositionDirector.md` and
   `LICENSE` at the top of the archive do not need to be copied.
   アーカイブの `BepInEx` フォルダを、ゲームのフォルダ（`HoneySelect2.exe` があるところ）に
   そのままコピーします。全部が正しい場所に入ります。アーカイブの直下にある
   `README_CompositionDirector.md` と `LICENSE` はコピー不要です。

   ```
   BepInEx\plugins\CompositionDirector\
       Composition Director.dll
   ```

   If you installed 0.15.0.0, the `README.md` and `LICENSE` it put in that folder can be deleted.
   0.15.0.0 を導入していた場合、そのときこのフォルダに入った `README.md` と `LICENSE` は削除してかまいません。
2. Launch the game once so the config file is generated.
   一度ゲームを起動して設定ファイルを生成させます。
3. **Set `01. General / Enable Plugin` to `true`.**
   **`01. General / Enable Plugin` を `true` にします。**
   In ConfigurationManager the plugin is listed as `HS2-Composition Director`.
   ConfigurationManager では `HS2-Composition Director` という名前で並んでいます。

> ⚠ Step 3 is not optional. `Enable Plugin` defaults to `false`, so **the plugin does
> nothing out of the box.** This is deliberate. Until it is on, the panel shows
> `Plugin Functions Disabled` at the top and its controls are greyed out.
> 
> ⚠ 手順3は必須です。`Enable Plugin` の既定値は `false` なので、
> **導入しただけでは何も起こりません。** 意図的な設計です。有効にするまでは、
> パネルの最上段に `Plugin Functions Disabled` と出て、操作はすべて灰色になります。

The panel itself is shown from the start, and remembers both whether you left it open and
where you dragged it. No hotkey has to be assigned.

パネルは既定で表示されます。開いたまま終了したか、どこへドラッグしたかも記憶して
次回に引き継ぎます。ホットキーの割り当ては必須ではありません。

---

## Usage / 使い方

The panel appears once an H scene starts.

Hシーンに入るとパネルが出ます。

### Typical workflow / 基本的な流れ

```
1. Place the characters, POS row -> SAVE    立ち位置を決めて POS 行の SAVE
2. Set up a shot you like, CAM row -> SAVE  構図を作って CAM 行の SAVE
3. Change position / play on                体位を変える・遊ぶ
4. Come back to the same position           同じ体位に戻ってくる
   -> placement and shot are restored       -> 立ち位置と構図が復元される
```

**Save the Position too.** When the animation changes, the camera is restored automatically only
if the current Position slot has saved data. Switching cameras with `◀` / `▶` or the hotkeys
works without it.

**Position も保存してください。** 体位を変えたときのカメラの自動復元は、現在の Position スロットに
保存データがあるときだけ働きます。`◀` / `▶` やホットキーでの Camera の切り替えは、
Position が未保存でも使えます。

To build a set of angles for one position, save into Camera slots 1–5, then cycle
between them with `◀` / `▶` or the hotkeys.

1つの体位に複数のアングルを用意するなら、Camera スロット1〜5に保存し、
`◀` / `▶` かホットキーで切り替えます。

### The panel / パネル

```
Map: Gymnasium Noon
CAM  ◀ 1 ▶  [SAVE]
POS  ◀ 1 ▶  [SAVE]
BAS  ◀ 1 ▶  [SAVE]
[CAM Copy]   [x] Shake
[icon] ▁▂▃▄▅▆▇█     move pad: plane move
[icon] ▁▂▃▄▅▆▇█     move pad: up / down
[icon] ▁▂▃▄▅▆▇█     move pad: Y rotation
```

- **`Map:`** — Which composition set is in use: the map's name, or an HS2 Custom Map Director
  config name. When the name is too long, the `Map:` label is dropped to make room.
  **`Map:`** — いま使っている構図セットの名前です。マップ名か、HS2 Custom Map Director の
  設定名が出ます。長い名前のときは `Map:` の文字を省いて名前に幅を回します。

- **`CAM` / `POS` / `BAS` rows** — Camera, Position and BasisPos. The number is the slot you
  are on. **`▶` goes to the next slot, `◀` to the previous one**, and the slot is applied
  immediately.
  **`CAM` / `POS` / `BAS` の行** — Camera・Position・BasisPos です。数字が現在のスロットで、
  **`▶` で次へ、`◀` で前へ**切り替え、即座に適用します。

- **`SAVE`** — Writes the current state into the slot shown on that row. Each row has
  its own SAVE; they do not affect each other.
  **`SAVE`** — その行に表示中のスロットへ現在の状態を保存します。行ごとに独立していて、
  互いに影響しません。

- **`CAM Copy`** — **Copies a whole camera set from one Position slot to another Position
  slot within the same animation.** That is the only thing it does, and the only thing it
  is for. It takes every configured Camera under the current Position slot at once.
  **`CAM Copy`** — **同一体位の別 Pos スロットへ、Cam 設定を丸ごと引き写すための機能です。**
  用途はそれだけです。現在の Position 配下にある設定済み Camera を、まとめて控えます。

- **`CAM Paste`** — The same button, relabelled once something has been copied. Writes the
  set into the Position slot you are on now and saves it. The clipboard is cleared after.
  **`CAM Paste`** — 控えがあるときに同じボタンの文言が変わったものです。現在の Position
  スロットへ書き込んで保存します。実行後、控えはクリアされます。

- **`Shake`** — Turns [camera sway](#camera-sway--カメラ揺動) on and off.
  **`Shake`** — [カメラ揺動](#camera-sway--カメラ揺動)のオンオフです。

- **Move pad** (the bottom three rows) — Moves the characters: plane move, up / down and
  Y rotation, from top to bottom. Where you press sets the speed.
  See [Character move pad](#character-move-pad--キャラ座標操作パッド).
  **操作パッド**（最下段の3段） — キャラを動かします。上から平面移動・上下移動・Y軸回転で、
  押した位置で速さが決まります。[キャラ座標操作パッド](#character-move-pad--キャラ座標操作パッド)を参照。

The window is draggable; its position is remembered.
ウィンドウはドラッグで移動でき、位置は記憶されます。

**While `Enable Plugin` is on, using the panel does not move the camera.** Clicking its buttons,
dragging the window or using the move pad leaves the shot alone, even if the pointer leaves the panel while the button is still
held. A camera drag started outside the panel carries on when it passes over the panel.

**`Enable Plugin` がオンの間は、パネルを操作してもカメラは動きません。** ボタンを押す・ウィンドウをドラッグする・操作パッドを使うとき、
押したままパネルの外へ出ても同じです。パネルの外で始めたカメラ操作は、パネルの上を通っても止まりません。

`15. UI / Panel Opacity` (0–100 %) makes the window and button backgrounds see-through, so more of
the scene shows behind the panel. Text, the move pad and the `Shake` checkbox stay solid.

`15. UI / Panel Opacity`（0〜100%）で、窓とボタンの地を透かして、パネルの奥の画面を見やすくできます。
文字・操作パッド・`Shake` のチェック欄は不透明のままです。

### Copying a camera set / カメラ設定の一括コピー

```
1. Position 1 with several cameras saved   Position 1 に複数の Camera を保存済み
2. [CAM Copy]                              控える
3. Switch to Position 2                    Position 2 へ切替
4. [CAM Paste]                             まとめて移植・自動保存
```

Because camera data is stored **relative to the first female character**, the angles are
reproduced correctly even though the characters are placed differently in the other slot.

カメラデータは**1人目の女性キャラ基準の相対座標**で保存されているため、
コピー先でキャラの配置が違っても、同じアングルが正しく再現されます。

The clipboard is cleared when you paste, when the animation changes, or when the scene ends.
Copying only works **within the same animation**.

控えは「ペースト時」「体位変更時」「シーン終了時」にクリアされます。
コピーは**同一体位内でのみ**動作します。

### Hotkeys / ホットキー

| Action / 動作                                   | Default / 既定             |
| --------------------------------------------- | ------------------------ |
| Toggle UI / UI表示切替                            | *(none — optional / 任意)* |
| Next camera slot / 次の Camera スロット             | `Mouse3`                 |
| Previous camera slot / 前の Camera スロット         | *(none — optional / 任意)* |
| Next position slot / 次の Position スロット         | `Mouse4`                 |
| Previous position slot / 前の Position スロット     | *(none — optional / 任意)* |
| Toggle camera sway / 揺動のオンオフ                   | *(none — optional / 任意)* |
| Sway stronger (hold) / 揺動を強く（押しっぱなし）          | *(none — optional / 任意)* |
| Sway weaker (hold) / 揺動を弱く（押しっぱなし）            | *(none — optional / 任意)* |
| BasisPos slot / BasisPos スロット切替               | *(panel only / パネルのみ)*   |

When the animation changes, the Position is applied automatically, followed by the Camera if
the Position has saved data.
体位が変わると Position が自動で適用され、Position が保存済みなら Camera も続けて適用されます。

#### Modifier keys / 修飾キー

Each of the four slot hotkeys has a **`... Modifiers`** setting directly below it, shown as
**Shift / Ctrl / Alt checkboxes** in ConfigurationManager.

スロット切替の4つのホットキーには、それぞれすぐ下に **`... Modifiers`** の設定があり、
ConfigurationManager では **Shift / Ctrl / Alt のチェックボックス**として表示されます。

This is meant for multi-button mice whose side buttons are fixed to shortcuts such as
`Ctrl+C` / `Ctrl+V`. To use such a button, set the hotkey to `C` and tick `Ctrl`. Whether a macro
that presses and releases within a single frame is always caught has not been confirmed.

多ボタンマウスのサイドボタンが `Ctrl+C` / `Ctrl+V` などに固定されている場合のための機能です。
そのボタンを使うなら、ホットキーを `C` にして `Ctrl` にチェックを入れます。押してから離すまでが
1フレームに収まるマクロを必ず拾えるかは未確認です。

- Left and right keys are not distinguished. / 左右のキーは区別しません。
- The combination must match exactly: `Ctrl` alone does not fire on `Ctrl+Shift`.
  組み合わせは完全一致です。`Ctrl` だけの割り当ては `Ctrl+Shift` では反応しません。
- Leave all boxes unchecked to keep the plain hotkey. / 全部外せば従来どおりの単独キーです。
- Make sure no other plugin uses the same combination in H scenes.
  Hシーンで同じ組み合わせを使う他のプラグインが無いか確認してください。

#### While typing / 文字入力中

While a text field has keyboard focus (for example ConfigurationManager's search box, or another
plugin's input field), **keyboard hotkeys are ignored**, so typing does not trigger them.
Hotkeys on mouse buttons still work.

文字入力欄にキーボードの入力先があるあいだ（ConfigurationManager の検索欄や、他のプラグインの
入力欄など）は、**キーボードに割り当てたホットキーは反応しません。** 入力した文字で誤作動しないためです。
マウスボタンに割り当てたホットキーは反応します。

For the same reason, the automatic camera-focus key press after a position change
(`09. Camera Focus`) is skipped while you are typing — otherwise it would be typed into the field.

同じ理由で、体位を変えたあとの自動フォーカスのキー押し（`09. Camera Focus`）も、
入力中は行いません。行うと入力欄に文字が入ってしまうためです。

---

## Character move pad / キャラ座標操作パッド

The bottom of the panel moves the characters. **Where you press picks both the operation and the
speed**, so there is no slider to go back to between moves.

パネルの最下段は、キャラを動かす操作パッドです。**押す場所1つで、操作と速さを同時に選べます。**
動かすたびに感度のスライダを触りに行く必要がありません。

| Row / 段     | Operation / 操作    | Drag / ドラッグ                                                                                                      |
| ----------- | ----------------- | ---------------------------------------------------------------------------------------------------------------- |
| Top / 上     | Plane move / 平面移動 | Along the floor, as seen from the camera: right → right on screen, up → away from the camera / 床に沿って、カメラから見た向きに。右へで画面の右、上へで奥へ |
| Middle / 中  | Up / down / 上下移動  | Up → higher, down → lower / 上へで高く、下へで低く                                                                          |
| Bottom / 下  | Y rotation / Y軸回転 | Right → counter-clockwise seen from above, the same way as the game's own control / 右へで上から見て反時計回り（ゲーム本来の操作と同じ向き）       |

Press with the left mouse button and drag; let go to stop.
左ボタンで押してドラッグし、離すと止まります。

**Speed.** Each row is a bar that widens to the right. The thin left end is the slowest and the wide
right end the fastest, changing smoothly (exponentially) in between. Pressing the icon on the left
gives the slowest speed. The speed is set when you press and stays the same for the whole drag; a
thin yellow line marks where you pressed.

**速さ。** 各段は右へ太くなる帯です。細い左端がいちばん遅く、太い右端がいちばん速く、その間はなめらかに
（指数的に）変わります。左のアイコンを押すと、いちばん遅い速さになります。速さは押した瞬間に決まり、
そのドラッグの間は変わりません。押した位置には黄色の細い線が出ます。

- **The pointer is hidden and held in place while you drag,** so the move keeps going at the edge of
  the screen — the panel can stay in a corner. When you let go, the pointer comes back where you pressed.
  **ドラッグ中はマウスカーソルが消え、押した位置に留まります。** 画面端でも動き続けるので、
  パネルを隅に置いたまま使えます。離すとカーソルは押した位置に戻ります。
- **Everyone in the scene moves together** (up to 2 female and 2 male characters), by the same amount,
  so their placement relative to each other is kept. Rotation turns them as a group around the middle
  of their positions.
  **画面のキャラ全員が、同じ量だけ一緒に動きます**（女性2名・男性2名まで）。互いの位置関係は崩れません。
  回転は、全員の位置の中心を軸にまとめて回ります。
- With `27. Camera Follow / Follow Character Movement` on (the default), the camera moves with them
  and the shot is kept.
  `27. Camera Follow / Follow Character Movement` がオン（既定）なら、カメラも付いてきて構図が保たれます。
- **Moving does not save anything.** Press SAVE on the POS row to keep the placement. There is no undo;
  to go back, switch to a saved Position slot again.
  **動かしただけでは保存されません。** 残すなら POS 行の SAVE を押します。取り消しはありません。
  元に戻すなら、保存済みの Position スロットへ切り替え直してください。
- The pad works only while `01. General / Enable Plugin` is on. Otherwise it is drawn faded and does
  nothing.
  `01. General / Enable Plugin` がオンのときだけ使えます。オフのときは薄く表示され、反応しません。

The speeds at both ends are set per operation in `30. Chara Move` — `Min` for the left end, `Max` for
the right end. They are amounts per 100 mouse counts, which is about 100 px of pointer travel at the
default Windows pointer speed with "Enhance pointer precision" turned off. Moves are in the game's own distance units, rotation in degrees.
The defaults were tuned by hand.

両端の速さは `30. Chara Move` で操作ごとに設定します（`Min` が左端、`Max` が右端）。単位は
「マウスの移動量 100 カウントあたり」で、Windows のポインター速度が既定で「ポインターの精度を高める」が無効なら、カーソルの移動でおよそ 100px です。
移動はゲーム内の距離、回転は度です。既定値は実機で調整したものです。

---

## Camera sway / カメラ揺動

Adds a slight handheld-camera shake by following one of the male character's bones.
**The composition is not changed** — only a small offset is added on top.

男性キャラのボーンの動きを拾って、控えめな手持ちカメラ風の揺れを加えます。
**構図そのものは変わりません。** 微小なオフセットが上乗せされるだけです。

Turn it on with the `Shake` toggle in the panel. Assign a key to `21. Sway / Sway Toggle Hotkey`
if you would rather use one.

パネルの `Shake` で切り替えます。キーで操作したい場合は
`21. Sway / Sway Toggle Hotkey` に任意のキーを割り当ててください。

**Strength can be adjusted while you play.** Assign keys to `21. Sway / Amplitude Up Hotkey`
and `Amplitude Down Hotkey`; holding one changes `Amplitude` continuously, and
`23. Sway / Amplitude Step` sets how fast it moves (percent per second). Watch the shake
itself as you hold the key — that is the feedback. Nothing is written to the config file
until you let go.

**強さはプレイ中に調整できます。** `21. Sway / Amplitude Up Hotkey` と
`Amplitude Down Hotkey` にキーを割り当てると、押している間 `Amplitude` が連続で変化します。
変化の速さは `23. Sway / Amplitude Step`（%/秒）。画面の揺れ方そのものを見ながら
決めてください。設定ファイルへはキーを離した時点で一度だけ書き込まれます。

| Setting / 設定 | Default / 既定 | What it does / 効果                                                 |
| ------------- | -------- | ----------------------------------------------------------------- |
| Target Bone   | `Kosi01` | Which bone drives the motion / 追従するボーン                            |
| Amplitude     | `60`%    | Strength. Raise for a stronger shake / 揺れの強さ                      |
| Max Offset    | `0.4`    | Hard cap. Prevents blow-ups / 暴走を防ぐ上限                             |
| Suppress Tail | `0.4`s   | Sway is muted for this long after a pose change / ポーズ切替後に揺れを止める時間 |
| Smoothing     | `18`     | Higher = the camera settles back faster / 高いほど早く戻る                |

The defaults were tuned by hand and are a good starting point. `Amplitude` is the one
most worth adjusting to taste.

既定値は実機で調整したものです。好みで変えるなら `Amplitude` が第一候補です。

Sway is automatically suppressed while the pose is switching, so status changes
(insertion, orgasm, speed changes) do not jolt the camera.

ポーズ切替中は自動的に抑制されるので、ステータス変化（挿入・絶頂・速度変更）で
カメラが跳ねることはありません。

---

## HS2 Custom Map Director / HS2 Custom Map Director との連携

**HS2 Custom Map Director is a plugin scheduled for a later release.**
Composition Director works fully without it; this section only applies once it is installed.

**HS2 Custom Map Director は後日リリース予定のプラグインです。**
Composition Director はこれが無くても全機能が動作します。この節は導入した場合の話です。

With it, a customised space saved as a config can have **its own composition set**, separate
from the base map's.

これを使うと、設定として保存したカスタム空間ごとに、ベースのマップとは**別の構図セット**を
持てます。

- When HS2 Custom Map Director loads or saves a config, Composition Director switches to the
  composition set with that config's name. A config that has no set yet starts empty.
  HS2 Custom Map Director が設定を読み込む・保存すると、その設定名の構図セットへ切り替わります。
  まだセットの無い設定は、空の状態から始まります。

- To start a config from the base map's compositions instead of from scratch, copy the map's file
  under the config's name — see
  [Reusing saved data on another map](#reusing-saved-data-on-another-map--保存した構図を他のマップで使う).
  一から作らずにベースのマップの構図から始めるなら、マップのファイルを設定名で複製します。
  [保存した構図を他のマップで使う](#reusing-saved-data-on-another-map--保存した構図を他のマップで使う)を参照してください。

- To keep using the map's own set while a config is loaded, turn
  `29. Custom Map Director / Follow CMD Config` off. The set switches at once. Loading or saving a
  config in HS2 Custom Map Director turns it back on.
  設定を読み込んだままマップ本来のセットを使うなら、`29. Custom Map Director / Follow CMD Config` を
  オフにします。その場でセットが切り替わります。HS2 Custom Map Director で設定を読み込む・保存すると、
  自動でオンに戻ります。

The `Map:` row tells you which set is active. Config-specific sets are stored as
`<config name>_custom.txt` (see [Saved data](#saved-data--データの保存先)).

どのセットを使っているかは `Map:` の行で分かります。設定ごとのセットは
`<設定名>_custom.txt` として保存されます（[データの保存先](#saved-data--データの保存先)）。

---

## Configuration / 設定項目

| #   | Section             | Key                              | Default   | Notes / 備考                                                          |
| --- | ------------------- | -------------------------------- | --------- | ------------------------------------------------------------------- |
| 01  | General             | Enable Plugin                    | `false`   | **Must be enabled / 要有効化**                                          |
| 02  | General             | Enable Camera Function           | `true`    | Position-only mode if `false`. Read at startup / `false` なら Position だけで動作。起動時に読む |
| 03  | Hotkeys             | Toggle UI                        | `None`    | Optional / 任意                                                       |
| 04  | Cam Hotkey          | Camera Change                    | `Mouse3`  | Next camera slot / 次へ                                               |
| 04  | Cam Hotkey          | Camera Change Modifiers          | `None`    | Shift / Ctrl / Alt                                                  |
| 04  | Cam Hotkey          | Camera Change (Prev)             | `None`    | Previous camera slot / 前へ                                           |
| 04  | Cam Hotkey          | Camera Change (Prev) Modifiers   | `None`    | Shift / Ctrl / Alt                                                  |
| 05  | Slots               | Max Camera Slots                 | `5`       | 1–9                                                                 |
| 06  | Pos Hotkey          | Position Change                  | `Mouse4`  | Next position slot / 次へ                                             |
| 06  | Pos Hotkey          | Position Change Modifiers        | `None`    | Shift / Ctrl / Alt                                                  |
| 06  | Pos Hotkey          | Position Change (Prev)           | `None`    | Previous position slot / 前へ                                         |
| 06  | Pos Hotkey          | Position Change (Prev) Modifiers | `None`    | Shift / Ctrl / Alt                                                  |
| 07  | Slots               | Max Position Slots               | `4`       | 1–9                                                                 |
| 08  | Slots               | Max Basis Position Slots         | `4`       | 1–9                                                                 |
| 09  | Camera Focus        | Auto Camera Focus Key            | `true`    |                                                                     |
| 10  | Camera Focus        | Camera Focus Key                 | `W_Chest` | `Q_Face` / `W_Chest` / `E_Crotch`                                   |
| 11  | Timing              | Camera Focus Delay               | `0.2`     | seconds (0.01–2) / 秒 |
| 12  | Timing              | Animation Change Delay           | `0.6`     | seconds (0.1–3) / 秒 |
| 15  | UI                  | Window Position X                | `300`     | Saved when you drag the panel / ドラッグで保存                             |
| 15  | UI                  | Show Panel                       | `true`    | Remembers the last state / 前回の状態を引き継ぐ                               |
| 15  | UI                  | Panel Opacity                    | `100`     | % (0–100). Backgrounds only / 地だけを透かす                                |
| 16  | UI                  | Window Position Y                | `200`     | Saved when you drag the panel / ドラッグで保存                             |
| 17  | Debug               | Show Debug Info                  | `false`   | Verbose logging / 詳しいログ |
| 18  | Debug               | CamDat Diagnostics               | `false`   | Coordinate-system diagnostics / 座標系の診断 |
| 19  | Debug               | Bone Diagnostics                 | `false`   | Bone / animation diagnostics / ボーン・アニメーションの診断 |
| 20  | Sway                | Enable Camera Sway               | `false`   |                                                                     |
| 21  | Sway                | Sway Toggle Hotkey               | `None`    | Optional / 任意                                                       |
| 21  | Sway                | Amplitude Up Hotkey              | `None`    | Hold to strengthen / 押している間ずっと強く                                    |
| 21  | Sway                | Amplitude Down Hotkey            | `None`    | Hold to weaken / 押している間ずっと弱く                                        |
| 22  | Sway                | Target Bone                      | `Kosi01`  |                                                                     |
| 23  | Sway                | Amplitude                        | `60`      | % (0–1000)                                                          |
| 23  | Sway                | Amplitude Step                   | `500`     | Hotkey adjust rate, %/sec (1–1000) / ホットキーでの変化の速さ（%/秒） |
| 24  | Sway                | Max Offset                       | `0.4`     | 0–5                                                                 |
| 25  | Sway                | Suppress Tail                    | `0.4`     | seconds (0–2) / 秒 |
| 26  | Sway                | Smoothing                        | `18`      | 0.5–20                                                              |
| 27  | Camera Follow       | Follow Character Movement        | `true`    | 3-axis + Y rotation / 3軸移動＋Y軸回転 |
| 28  | Data                | Data Directory                   | *(empty / 空)* | Where saved data goes. Read at startup. See [Saved data](#saved-data--データの保存先) / 保存先。起動時に読む |
| 29  | Custom Map Director | Follow CMD Config                | `true`    | Follow HS2 Custom Map Director's config / HS2 Custom Map Director の設定に追従 |
| 30  | Chara Move          | Plane Min                        | `0.2`     | Move pad, left end. Per 100 mouse counts (0.001–100) / 左端             |
| 30  | Chara Move          | Plane Max                        | `50`      | Right end (0.001–100) / 右端                                          |
| 30  | Chara Move          | Vertical Min                     | `0.2`     | 0.001–100                                                           |
| 30  | Chara Move          | Vertical Max                     | `20`      | 0.001–100                                                           |
| 30  | Chara Move          | Rotation Min                     | `2`       | Degrees (0.01–360) / 度                                              |
| 30  | Chara Move          | Rotation Max                     | `80`      | Degrees (0.01–360) / 度                                              |

**13 and 14 are intentionally absent** — two settings were removed during development and the
numbering was left as it was.

**13 と 14 は欠番**です。開発中に設定を2つ削除しましたが、番号は詰めていません。

> ⚠ **Lowering a slot count is safe.** Data beyond the new limit is kept in memory and
> written back; raise the count again and it reappears. Camera and Position arrays also grow
> on demand when you raise the limit mid-session.
> 
> ⚠ **スロット数を減らしても安全です。** 上限を超えるデータはメモリ上に保持されて書き戻されるため、
> 設定を戻せば再び使えます。プレイ中に増やした場合も配列がその場で拡張されます。

---

## Saved data / データの保存先

```
<GameRoot>\UserData\setting_CompositionDirector\<MapKey>.txt
<GameRoot>\UserData\setting_CompositionDirector\<config name>_custom.txt
```

`<GameRoot>` is the game folder. The second form is created by the HS2 Custom Map Director
integration, or by copying a file as described in
[Reusing saved data on another map](#reusing-saved-data-on-another-map--保存した構図を他のマップで使う).

`<GameRoot>` はゲームのフォルダです。2行目の形式は HS2 Custom Map Director との連携で作られるほか、
[保存した構図を他のマップで使う](#reusing-saved-data-on-another-map--保存した構図を他のマップで使う)の手順で
複製して作ることもできます。

Before v0.16.5.0 the folder was named `CompositionDirector_save`. When the default folder is used
(`28. Data / Data Directory` is empty or cannot be used), the old folder is renamed to the new name at
startup, so saved data carries over with nothing to do. If both folders exist, the new one is used
and the old one is left as it is. If the rename fails (for example, a file in it is open in another
program), the old folder is used until the next start, when the rename is tried again. A usable
`Data Directory` you have set is used as written, even if it names the old folder. To move to the
new folder in that case, clear `Data Directory` and restart the game; the old folder is then renamed.

v0.16.5.0 より前のフォルダ名は `CompositionDirector_save` でした。既定のフォルダを使うとき
（`28. Data / Data Directory` が空か、指定したフォルダが使えないとき）は、起動時に旧フォルダを新しい名前へ
改名するので、作業をしなくても保存データは引き継がれます。両方あるときは新しいフォルダを使い、旧フォルダには
触れません。改名できなければ（中のファイルを他のプログラムで開いているなど）、次の起動までは旧フォルダを使い、
次の起動でまた改名を試みます。`Data Directory` に使えるフォルダを指定している場合は、旧フォルダを指していても
指定どおりに使います。その場合に新しいフォルダへ移すには、`Data Directory` を空にしてゲームを再起動します
（旧フォルダが改名されます）。

To keep the data somewhere else, set `28. Data / Data Directory` and restart the game — the setting
is read only at startup. Files already saved are not moved, so move them to the new folder yourself.
If the folder cannot be used, the default folder is kept. A leading `<GameRoot>` in that setting is
replaced with the game folder, so `<GameRoot>\UserData\MyCompositions` works as written.

保存先を変えるなら `28. Data / Data Directory` を指定し、ゲームを再起動します（起動時にだけ読みます）。
保存済みのファイルは移動されないので、新しいフォルダへ自分で移してください。使えないフォルダなら既定の
フォルダのままになります。先頭に `<GameRoot>` と書くと
ゲームのフォルダに置き換わるので、`<GameRoot>\UserData\MyCompositions` のように書けます。

One plain-text file per map, human-readable and hand-editable. The format is documented in a
comment header inside each file.

マップごとに1ファイル。プレーンテキストで手編集も可能です。書式は各ファイル先頭のコメントに記載。

```
Pos_[MapKey]_[ActionID]_[PosSlot]=f1x,f1y,f1z,f1rot|f2...|m1...|m2...
Cam_[MapKey]_[ActionID]_[PosSlot]_[CamSlot]=posx,posy,posz|rotx,roty,rotz|dirx,diry,dirz|fov
BasisPos_[MapKey]_[BasisSlot]=f1x,f1y,f1z,f1rot|f2...|m1...|m2...
```

Slot numbers in the file start at 0: slot 1 on the panel is `0` in the file.
ファイル内のスロット番号は0始まりです（パネルの 1 がファイルの 0）。

To reset everything, delete the folder. To reset one map, delete that map's file.
全消去はフォルダごと、マップ単位の消去はそのファイルを削除してください。

Data is keyed by map name, so **changing your MOD set can change the key** and make old data
stop matching. If saved compositions stop loading, check the name shown in the panel's `Map:` row.

データはマップ名で引くため、**MOD構成を変えるとキーが変わる**ことがあります。
保存した構図が読み込まれなくなったら、パネルの `Map:` の行に出ている名前を確認してください。

### Reusing saved data on another map / 保存した構図を他のマップで使う

Compositions saved on one map can be used on another map, or on an HS2 Custom Map Director config,
by copying the data file and renaming the copy to the target's file name.
HS2 Custom Map Director is a plugin scheduled for a later release.

あるマップで保存した構図は、データファイルを複製して流用先のファイル名に変えれば、
他のマップや HS2 Custom Map Director の設定でも使えます。
HS2 Custom Map Director は後日リリース予定のプラグインです。

**Check what carries over first.** Camera data is relative to the first female character, so the
angles on her come along unchanged (on a different map the camera can still end up behind a wall).
Position and BasisPos are absolute coordinates in the map, so they only fit a place with the same
layout at the same coordinates — typically an HS2 Custom Map Director config built on that map.
On a map laid out differently, every time an animation with a saved Position starts, the characters
are moved to where they stood on the original map, possibly inside a wall or outside the room, and
the camera goes with them. For such a map, see step 4.

**先に、何が引き継がれるかを確認してください。** Camera は1人目の女性キャラ基準の相対座標なので、
アングルはそのまま使えます（別のマップでは、カメラが壁の向こうに回り込むこともあります）。
Position と BasisPos はマップ内の絶対座標なので、同じ造りが同じ座標にある場所でしか合いません。
代表的なのは、そのマップをベースに作った HS2 Custom Map Director の設定です。
造りの違うマップでは、Position を保存した体位が始まるたびに、キャラが元のマップで立っていた座標へ移され、
壁の中や部屋の外に出ることがあります。カメラもそれに付いていきます。そのようなマップでは手順4を参照してください。

Day, evening and night versions of a map (such as `Gymnasium Noon`) are usually separate maps with
names of their own, each with its own file, and they do not necessarily share coordinates.
The `Map:` row shows which name is in use.

昼・夕・夜などの時間帯違いのマップは、たいてい名前の違う別のマップとして扱われ（`Gymnasium Noon` など）、
ファイルも別です。座標が共通とは限りません。どの名前が使われているかは `Map:` の行で分かります。

1. **Find the file names.** In an H scene on the target map — with the target config loaded, for an
   HS2 Custom Map Director config — read the name in the panel's `Map:` row. The target file is
   `<that name>.txt` for a map, or `<that name>_custom.txt` for a config (the row then shows the
   config name). Characters that cannot be used in file names (`\ / : * ? " < > |`) become `_`.
   The source file is named the same way.
   **ファイル名を調べます。** 流用先のマップの Hシーンで（HS2 Custom Map Director の設定なら、それを
   読み込んだ状態で）パネルの `Map:` の行の名前を見ます。流用先のファイルは、マップなら `<その名前>.txt`、
   設定なら `<その名前>_custom.txt` です（このとき行には設定名が出ています）。ファイル名に使えない文字
   （`\ / : * ? " < > |`）は `_` に置き換わります。流用元のファイル名も同じ決まりです。

   If nothing has been saved on the target yet, it has no file. Pressing any SAVE there once creates
   it under the right name — it will be the newest file in the folder.
   流用先でまだ何も保存していなければ、ファイルはありません。そこでどれかの SAVE を一度押すと、
   正しい名前でファイルが作られます（フォルダ内でいちばん新しいファイルになります）。

2. **Leave the H scene,** and do the rest outside it. While a set is in use, Composition Director
   works from what it holds in memory: edits to its file are not picked up, and every SAVE
   (including `CAM Paste`) writes the set in memory over the file. A copy made while the target is
   in use is lost at the next SAVE.
   **Hシーンを出て**、以降の作業は Hシーンの外で行います。使用中の構図セットはメモリ上の内容で動いており、
   ファイルを書き換えても反映されず、SAVE（`CAM Paste` を含む）のたびにメモリ上の内容でファイルが
   上書きされます。使用中に複製しても、次の SAVE で消えます。

3. **Open the data folder** — `<GameRoot>\UserData\setting_CompositionDirector\`, or the folder set in
   `28. Data / Data Directory`. If the target file already exists, move it out of the folder and keep
   it as a backup. The copy replaces it entirely, and Explorer cannot rename a file onto a name that
   is already taken.
   **データのフォルダを開きます。** `<GameRoot>\UserData\setting_CompositionDirector\`、または
   `28. Data / Data Directory` で指定したフォルダです。流用先のファイルがすでにあれば、フォルダの外へ移して
   バックアップにします。複製したファイルで丸ごと置き換えるので、そこにあった構図は残りません。
   また、エクスプローラーでは既存のファイルと同じ名前には改名できません。

4. **Copy the source file and rename the copy** to the target file name. If Explorer hides file
   extensions, type the name without `.txt`; otherwise the file becomes `<name>.txt.txt` and is
   never read.
   **流用元のファイルを複製し、複製を流用先のファイル名に改名します。** エクスプローラーで拡張子を
   表示していない場合は `.txt` を付けずに入力します。付けると `<名前>.txt.txt` になり、読み込まれません。

   For a map laid out differently, it is usually easier to open the copy in a text editor and delete
   the `Pos_` and `BasisPos_` lines, keeping only the `Cam_` lines. The characters then start where
   the game places them. Until you save a Position there again, the copied cameras are not restored
   automatically, but `◀` / `▶` and the hotkeys call them up.
   造りの違うマップなら、複製をテキストエディタで開いて `Pos_` と `BasisPos_` の行を消し、`Cam_` の行だけを
   残すほうが楽です。キャラはゲームが置く位置から始まります。Position を保存し直すまでカメラは自動では
   復元されませんが、`◀` / `▶` やホットキーで呼び出せます。

5. **Enter the H scene on the target map** (for an HS2 Custom Map Director config, load that config
   too). The copied compositions are used from here.
   **流用先のマップで Hシーンに入ります**（HS2 Custom Map Director の設定なら、その設定も読み込みます）。
   ここから複製した構図が使われます。

6. **Fix the Positions where needed.** If the characters do not stand where they should, or you
   deleted the `Pos_` lines, place them and press SAVE on the POS row. Positions are kept per
   animation and Position slot, so repeat this for each one you use. From then on that placement is
   restored, and the cameras saved under that slot frame the characters there.
   **必要に応じて Position を直します。** 立ち位置が合わないとき、または `Pos_` の行を消したときは、
   キャラを置いて POS 行の SAVE を押します。Position は体位と Position スロットごとに保存されるので、
   使うものそれぞれで行います。以後はその位置が復元され、そのスロットに保存済みのカメラもその位置で
   再現されます。

- The map name written inside each line (`Pos_[MapKey]_...`) does not need editing. It is ignored
  when the file is read and rewritten with the current name at the next save. The comment lines at
  the top are rewritten on every save as well.
  各行に書かれたマップ名（`Pos_[MapKey]_...` の部分）は書き換え不要です。読み込み時には無視され、
  次の保存で現在の名前に書き直されます。先頭のコメント行も保存のたびに書き直されます。
- Copied BasisPos slots keep the original map's coordinates, unless you deleted those lines. They are
  applied only when you switch slots on the `BAS` row, which moves the characters there; place them
  again and press SAVE on that row to overwrite the slot.
  複製した BasisPos も、行を消していなければ元のマップの座標のままです。適用されるのは `BAS` の行で
  スロットを切り替えたときだけで、キャラはその座標へ移ります。置き直してその行の SAVE を押せば上書きできます。

---

## Known limitations / 既知の制限

This is a beta. The following are known and understood.
β版です。以下は把握済みの制限です。

- **A position with no saved camera keeps the previous position's camera, then auto-focus runs.**
  This is intentional — camera handling on that path is left to the game's own behaviour.
  **Camera 未設定の体位では、直前の体位のカメラが残ったままオートフォーカスが走ります。**
  意図的な仕様で、この経路はゲーム本来の挙動に委ねています。

- **The camera is anchored to the first female character.** Camera data is saved relative to her and
  camera follow tracks her, so the shot keeps her framed. Up to 2 female and 2 male characters are
  saved and moved.
  **カメラの基準は1人目の女性キャラです。** カメラは彼女を基準に保存され、追従も彼女を見るので、構図は
  彼女に合わせて保たれます。保存・移動の対象は女性2名・男性2名までです。

- **Camera sway and the move pad are untested in VR.** Sway may cause discomfort; leave it off in VR.
  **VR での揺動と操作パッドは未検証です。** 揺動は酔う可能性があるので、VR では切っておいてください。

- **Opening ConfigurationManager during a move-pad drag can leave the mouse pointer hidden after it
  closes.** The game's own camera drag behaves the same way.
  **操作パッドのドラッグ中に ConfigurationManager を開くと、閉じたあともマウスカーソルが消えたままになることがあります。**
  ゲーム本来のカメラのドラッグでも同じです。

- **A middle-button drag (camera pan) started on the panel may still move the camera.** The game
  can replace the camera's input condition after Composition Director has set it for the frame.
  **パネルの上で始めた中ボタンのドラッグ（カメラの平行移動）では、カメラが動くことがあります。**
  Composition Director がそのフレームのカメラの入力条件を整えた後に、ゲームが条件を差し替えることがあるためです。

- **Camera sets can only be copied within the same animation.** Another animation puts the
  characters in a different pose, so the copied shots would not frame them usefully.
  **カメラ設定のコピーは同一体位内だけです。** 体位が違えばキャラの姿勢も違い、使える構図にならないためです。

- **Keyboard hotkeys stay disabled while a text field keeps keyboard focus.** This keeps typing from
  triggering them. Hotkeys on mouse buttons are not affected.
  **文字入力欄が入力先を持っている間は、キーボードのホットキーは止まったままです。** 入力した文字で
  誤作動しないためです。マウスボタンのホットキーは影響を受けません。

---

## For developers / 開発者向け仕様解説

This section is for people (and AI assistants) reading the source. It describes the current
design and why it is that way, not the development history.

ソースを読む人（と AI）向けの章です。今の設計と、そうした理由を書きます。開発の経緯は書きません。

### Architecture / 構成

```
Awake
  └ config (sections 01–30) → Harmony patches → start the 1-second polling coroutine
Polling (every second)
  ├ H scene appears  → find CameraControl_Ver2, resolve the CamDat fields by reflection
  ├ MapKey resolved  → load the data file → apply Position → apply Camera (or the game's auto-focus)
  └ animation change → apply Position → apply Camera (or the game's auto-focus)
Update (every frame)
  ├ HS2 Custom Map Director link   config name → composition set
  ├ hotkeys                        slot changes
  ├ move pad                       move the characters
  ├ camera input gate              re-wrap NoCtrlCondition / ZoomCondition
  └ camera follow                  rewrite CamDat from the first female character's movement
LateUpdate (the game's camera)
  └ BaseCameraControl_Ver2: input → CamDat → CameraUpdate() → [Postfix] camera sway
OnGUI
  └ the panel (GUI.Window), including the move pad's press and release
```

Classes: `CompositionDirector` (the plugin; everything above except the game's own camera code),
`CompositionSet` → `PositionSlotData` → `CameraState` (one animation's Position slots and the Camera
slots under each), `BasisPositionSet` (per map), `Vector3Data` (one stored vector plus a Y rotation,
used by all of these), `VersionInfo` (version and GUID), `ConfigurationManagerAttributes` (ordering hints for
ConfigurationManager), and the nested Harmony patch classes `CameraSwayPatch` and `SetBaseTracePatch`
(`BaseCameraControlPatch` is left unregistered; see Pitfalls).

クラス: `CompositionDirector`（本体。上の流れのうち、ゲーム自身のカメラ以外のすべて）、`CompositionSet` →
`PositionSlotData` → `CameraState`（1体位の Position スロットと、その下の Camera スロット）、`BasisPositionSet`
（マップ単位）、`Vector3Data`（保存する座標1つと Y 軸回転。上のすべてが使う）、`VersionInfo`（版数と GUID）、`ConfigurationManagerAttributes`（ConfigurationManager での並び順の指定）、入れ子の Harmony
パッチ `CameraSwayPatch`・`SetBaseTracePatch`（`BaseCameraControlPatch` は未登録。落とし穴を参照）。

The camera is drawn from `CamDat` (look-at point `Pos`, angles `Rot`, camera-local offset `Dir`,
`Fov`) relative to `transBase`, the base point the game sets for each animation:
`rotation = transBase.rotation * Euler(Rot)`, `position = rotation * Dir + transBase.TransformPoint(Pos)`.
`transBase` does not follow the characters when they are moved afterwards.

カメラは `CamDat`（注視点 `Pos`・角度 `Rot`・カメラローカルのオフセット `Dir`・`Fov`）から、ゲームが体位ごとに
置く基準点 `transBase` を基準に描かれます:
`rotation = transBase.rotation * Euler(Rot)`、`position = rotation * Dir + transBase.TransformPoint(Pos)`。
`transBase` は、その後キャラを動かしても付いてきません。

### Source map / ソースの地図

| File | |
|---|---|
| `Composition Director/CompositionDirector.cs` | The whole plugin in one file. `// === … ===` comments (in Japanese) head the main blocks, such as the config, camera follow, sway, move pad, camera input gate and HS2 Custom Map Director link. A feature's fields and methods are not always next to each other / 本体。1ファイル。Config・カメラ追従・揺動・操作パッド・カメラ入力の遮断・HS2 Custom Map Director 連携などの主な塊の頭に `// === … ===` のコメント（日本語）がある。1つの機能のフィールドとメソッドが離れていることもある |
| `Composition Director/Resources/CharaMoveUI.png` | The move pad image (135×99), embedded into the DLL. The csproj's `LogicalName="CharaMoveUI.png"` must match `MOVE_PAD_RESOURCE` in the source / 操作パッドの図柄。DLL に埋め込む。csproj の `LogicalName` はソースの `MOVE_PAD_RESOURCE` と一致させる |
| `Composition Director/Properties/AssemblyInfo.cs` | `AssemblyVersion` / `AssemblyFileVersion`, which only affect the DLL's file properties. The version BepInEx shows is `VersionInfo.PluginVersion`; keep these in step with it by hand / DLL のファイルプロパティ用の版数。BepInEx が表示する版は `VersionInfo.PluginVersion` が正で、ここは手で揃える |
| `Composition Director/lib/` | Reference DLLs, not included (see [`lib/README.md`](Composition%20Director/lib/README.md)) / 参照 DLL。同梱しない |

The source is **UTF-8 without BOM, CRLF**. `.gitattributes` turns off line-ending conversion so the
published source stays byte-identical to the tested build.

ソースは **UTF-8（BOM なし）・CRLF** です。`.gitattributes` で改行の変換を止め、公開ソースを動作確認した
ビルドとバイト一致に保っています。

### Data formats / 保存形式

**Data file** — `<data folder>\<MapKey>.txt`, or `<config name>_custom.txt` for an HS2 Custom Map
Director config. The data folder is `28. Data / Data Directory` (read at startup), or
`<GameRoot>\UserData\setting_CompositionDirector` when it is empty or unusable (`BepInEx\config\CompositionDirector` if
that cannot be created). When the default folder is used and does not exist yet, the pre-v0.16.5.0
folder `CompositionDirector_save` is renamed to it (`UseDefaultDataDirectory()`). Characters not
allowed in file names become `_`.

**データファイル** — `<データのフォルダ>\<MapKey>.txt`。HS2 Custom Map Director の設定なら
`<設定名>_custom.txt`。データのフォルダは `28. Data / Data Directory`（起動時に読む）、空か使えなければ
`<GameRoot>\UserData\setting_CompositionDirector`（作れなければ `BepInEx\config\CompositionDirector`）。
既定のフォルダを使い、それがまだ無ければ、v0.16.5.0 より前のフォルダ `CompositionDirector_save` を改名して
使います（`UseDefaultDataDirectory()`）。ファイル名に使えない文字は `_` に置き換えます。

```
Pos_[MapKey]_[ActionID]_[PosSlot]=f1x,f1y,f1z,f1rot|f2...|m1...|m2...
Cam_[MapKey]_[ActionID]_[PosSlot]_[CamSlot]=posx,posy,posz|rotx,roty,rotz|dirx,diry,dirz|fov
BasisPos_[MapKey]_[BasisSlot]=f1x,f1y,f1z,f1rot|f2...|m1...|m2...
```

| | |
|---|---|
| `Pos_`, `BasisPos_` | World position and Y rotation of female 1, female 2, male 1, male 2 / 女性1・女性2・男性1・男性2 のワールド座標と Y 回転 |
| `Cam_` | `CamDat` stored relative to the first female character: `pos` is her local point, `rot.y` is relative to her yaw, `dir` and `fov` as is / 1人目の女性キャラ基準で保存した `CamDat`。`pos` は彼女のローカル座標、`rot.y` は彼女の向きとの差、`dir` と `fov` はそのまま |
| Slot numbers / スロット番号 | 0-based (slot 1 on the panel is `0`) / 0始まり（パネルの 1 が `0`） |
| Keys / キー | Parsed **from the end** (`Split('_')`), so a MapKey may contain `_`. The MapKey part is not checked when reading and is rewritten with the current key on the next save / **末尾から**読む。MapKey に `_` があっても壊れない。読み込み時は MapKey の部分を見ず、次の保存で今の鍵に書き直す |
| `#` lines / `#` の行 | A comment header describing the format, rewritten on every save / 書式を説明するコメント。保存のたびに書き直す |

There is no format version in the file. Slots beyond the configured count are kept in memory and
written back.

ファイルに形式の版数はありません。設定のスロット数を超えるデータもメモリ上に保持し、そのまま書き戻します。

**MapKey** — the first that succeeds: `BaseMap.infoTable[mapID].MapNames.First()`, the active
scene's name, the first child of `CommonSpace` whose name does not start with `cha` (or else its
first child), then `"DefaultMap"`. With HS2 Custom Map
Director, the loaded config's name is used instead (see Interfaces).

**MapKey** — 次のうち最初に取れたもの: `BaseMap.infoTable[mapID].MapNames.First()`、アクティブなシーンの名前、
`CommonSpace` の子で名前が `cha` で始まらない最初のもの（無ければ最初の子）、`"DefaultMap"`。HS2 Custom Map Director の設定を読み込んでいれば、
その設定名を使います（外部との接点を参照）。

**Config file** — `BepInEx\config\com.isimodaman.hs2.compositiondirector.cfg`; the name comes from the GUID.

**設定ファイル** — `BepInEx\config\com.isimodaman.hs2.compositiondirector.cfg`。名前は GUID から決まります。

### Interfaces / 外部との接点

Composition Director publishes no API to other plugins.

Composition Director がほかのプラグインに公開している API はありません。

**Read at run time by name / 実行時に名前で読んでいるもの**

| Target | |
|---|---|
| `HS2_ImporterCore.HS2_ImporterCore` (HS2 Custom Map Director) | Static `CurrentConfigName` (string) and `ConfigLoadSerial` (int). Looked up by type name with no assembly reference, at most once a second until found. The set is switched only when the name changes: the serial also changes when the config is saved, and reloading then would discard unsaved edits / 静的な `CurrentConfigName` と `ConfigLoadSerial`。アセンブリを参照せず型名で探し、見つかるまで1秒に1回まで探す。セットを切り替えるのは名前が変わったときだけ（保存でも serial が変わるので、そこで読み直すと編集中の内容が消える） |
| `BaseCameraControl_Ver2` (members) | The class itself is referenced, but its field `CamDat` is protected (a protected struct with `Pos`, `Rot`, `Dir`, `Fov`), so it is read by reflection; `transBase`, `limitFov`, `limitFovMin` and the property `thisCamera` are read the same way / クラス自体は参照しているが、フィールド `CamDat` は protected（`Pos`・`Rot`・`Dir`・`Fov` を持つ protected な構造体）なのでリフレクションで読む。`transBase`・`limitFov`・`limitFovMin`・プロパティ `thisCamera` も同じ方法で読む |
| `UnityEngine.ImageConversion.LoadImage` | Loads the embedded move pad image / 埋め込んだ操作パッドの図柄を読む |
| `GUIStyle.alignment` | Set by name, so `TextAnchor` needs no reference / 名前で設定する。`TextAnchor` を参照しないため |

**Harmony patches / Harmony パッチ**

| Target | |
|---|---|
| `HScene.ChangeAnimation` (postfix) | Logging only / ログのみ |
| `HScene.OnDestroy` (prefix) | Logging only / ログのみ |
| `BaseCameraControl_Ver2.CameraUpdate` (postfix) | Adds the camera sway offset to the camera transform / 揺動のオフセットをカメラの transform に足す |
| `BaseCameraControl_Ver2.SetBase` (postfix) | Diagnostics only / 診断のみ |

**Game delegates it wraps (not Harmony) / 包んでいるゲームのデリゲート（Harmony ではない）**

`BaseCameraControl_Ver2.NoCtrlCondition` and `ZoomCondition` are wrapped, keeping the original
condition, so that using the panel does not move the camera. The wrap is checked and re-applied every
frame, because the game replaces `NoCtrlCondition` outright (`GlobalMethod.setCameraMoveFlag`).

`BaseCameraControl_Ver2.NoCtrlCondition` と `ZoomCondition` を、元の条件を残したまま包みます。パネルの操作で
カメラを動かさないためです。ゲームは `NoCtrlCondition` を丸ごと差し替える（`GlobalMethod.setCameraMoveFlag`）ので、
毎フレーム確かめて包み直します。

**Win32 / Win32 の呼び出し** — `keybd_event` sends the game's focus key (`Q` / `W` / `E`, then `/`)
for auto-focus; `GetCursorPos` / `SetCursorPos` hold the pointer still during a move-pad drag.

**Win32 / Win32 の呼び出し** — `keybd_event` でオートフォーカスのキー（`Q` / `W` / `E`、続けて `/`）を送ります。
`GetCursorPos` / `SetCursorPos` で、操作パッドのドラッグ中にカーソルを留めます。

**Do not change after release / 配布後に変えてはいけないもの**

- The GUID `com.isimodaman.hs2.compositiondirector` (it names the config file)
  GUID（設定ファイルの名前になる）
- Config section and key names (renaming loses users' values)
  Config のセクション名とキー名（変えると利用者の設定値が引き継がれない）
- The data file names, line formats, 0-based slots and parsing keys from the end, and the default
  data folder (v0.16.5.0 renamed it and renames the old folder at startup; a further change needs the
  same)
  データファイルの名前・行の書式・0始まりのスロット・キーを末尾から読むこと、既定のデータのフォルダ
  （v0.16.5.0 で改名し、起動時に旧フォルダを改名している。また変えるなら同じ手当てが要る）
- The HS2 Custom Map Director contract: the type name and the two property names above
  HS2 Custom Map Director との取り決め（上の型名と2つのプロパティ名）

### Design decisions / 設計上の判断

- **The composition is written to `CamDat`; temporary effects to the camera transform.** Camera follow
  rewrites `CamDat`, because the followed shot is what should be saved and what the user's camera keys
  move from. Sway is added in a `CameraUpdate` postfix, so it never ends up in saved data and does not
  accumulate.
  **構図は `CamDat` に、一時的な演出はカメラの transform に書きます。** 追従は `CamDat` を書き換えます。追従した
  構図こそ保存されるべき値で、ユーザーのカメラ操作の基準でもあるためです。揺動は `CameraUpdate` の Postfix で
  足すので、保存データに入らず、積み重なりもしません。
- **Camera data is saved relative to the first female character and restored relative to the current
  `transBase`.** The game's own state (`transBase`) is never changed. `Dir` is camera-local and needs no
  conversion; pitch and roll pass through because both `transBase` and the characters rotate only
  around Y.
  **カメラは1人目の女性キャラ基準で保存し、その時点の `transBase` 基準へ戻して復元します。** ゲームの状態
  （`transBase`）には触りません。`Dir` はカメラローカルなので変換不要です。`transBase` もキャラも Y 軸まわりにしか
  回らないので、ピッチとロールはそのまま通せます。
- **FOV is written to both `CamDat.Fov` and the camera's `fieldOfView`,** clamped to the actual
  `limitFovMin` / `limitFov` read at run time. Writing only one makes the value jump at the next user
  input. The user's FOV is captured only when the game's FOV keys are pressed: watching for changes
  cannot tell the user from the game's own resets.
  **FOV は `CamDat.Fov` とカメラの `fieldOfView` の両方に書きます。** 実行時に読んだ `limitFovMin` / `limitFov` の
  実値で制限します。片方だけだと、次のユーザー操作で値が飛びます。ユーザーの FOV を取り込むのは、ゲームの
  FOV 操作キーが押されたときだけです。変化を見張る方式では、ユーザーの操作とゲーム自身のリセットを区別できません。
- **Camera follow is suppressed explicitly while Composition Director restores a Position, a BasisPos
  or a camera, and re-anchored on an animation change.** A jump threshold (5.0 units / 45° per frame) is only a
  safety net: manual moves were measured at up to 1.5 units per frame and animation-change teleports
  at 10.7 or more. The move pad moves the characters with follow left on, and its frames skip the
  threshold.
  **追従は、Composition Director が Position・BasisPos・カメラを復元する間は明示的に止め、体位変更では基準を張り直します。**
  1フレームの変位の閾値（5.0 ユニット / 45°）は保険です。実測では手動の移動が1フレーム最大 1.5、体位変更の
  瞬間移動が 10.7 以上でした。操作パッドは追従を止めずにキャラを動かし、そのフレームは閾値の判定を飛ばします。
- **The move pad reads `Input.GetAxis("Mouse X/Y")` × 10, not cursor positions.** The axis keeps
  reporting at the screen edge, where the cursor stops (the panel is meant to sit at an edge). 10 undoes
  the InputManager's mouse sensitivity of 0.1. The pointer is hidden and held at the press point, the
  same way the game's camera drag does it.
  **操作パッドは、カーソルの位置ではなく `Input.GetAxis("Mouse X/Y")` × 10 を読みます。** カーソルが止まる画面端
  でも値が出るためです（パネルは画面端に置く前提）。10 は InputManager のマウス感度 0.1 の逆数です。カーソルは
  隠して押した点に留めます。ゲームのカメラのドラッグと同じ方式です。
- **The move pad does not hold `GUIUtility.hotControl`.** It is one value for the whole process, and
  other plugins react to it being non-zero (one disables the game camera while it is). The drag is
  tracked with the plugin's own state, and its mouse events are marked used.
  **操作パッドは `GUIUtility.hotControl` を握りません。** プロセス全体で1つの値で、0 でないことに反応するプラグインが
  あります（0 でない間ゲームのカメラを止めるものもある）。ドラッグはプラグイン自身の状態で追い、マウスのイベントは
  使用済みにします。
- **The panel uses `GUI.Window` for its fixed 160 px width and measures its height from the layout on
  each repaint.** `GUILayout.Window` would widen to fit its content.
  **パネルは幅 160px を固定するために `GUI.Window` を使い、高さは描画のたびにレイアウトから測ります。**
  `GUILayout.Window` だと中身に合わせて広がります。
- **Only the needed assemblies are referenced.** `TextAnchor` and `ImageConversion` are reached by
  reflection, and HS2 Custom Map Director by type name, so the build needs no extra DLLs and runs without
  that plugin.
  **参照するアセンブリは必要最小限です。** `TextAnchor` と `ImageConversion` はリフレクションで、
  HS2 Custom Map Director は型名でたどるので、ビルドに余計な DLL が要らず、そのプラグインが無くても動きます。
- **Saved data lives in `UserData`,** not under `BepInEx\plugins`, which mod pack updates replace.
  **保存データは `UserData` に置きます。** MOD パックの更新で置き換わる `BepInEx\plugins` の下には置きません。

### Pitfalls / 落とし穴

- **Writing the camera transform before `CameraUpdate()` has no visible effect.** `CameraUpdate()`
  rebuilds the transform from `CamDat` every frame. Change `CamDat`, or write the transform in a
  postfix of `CameraUpdate()`.
  **`CameraUpdate()` より前にカメラの transform を書いても画面には出ません。** `CameraUpdate()` が毎フレーム `CamDat`
  から作り直します。`CamDat` を変えるか、`CameraUpdate()` の Postfix で書くこと。
- **Decompiled field initializers are not the values at run time.** Unity uses the values stored in the
  scene (`limitFov` is initialized to 40 in code but is 60 in the H scene). Measure before reasoning
  from them.
  **逆コンパイルで見えるフィールドの初期化子は、実行時の値ではありません。** Unity はシーンに保存された値を使います
  （`limitFov` はコード上 40 だが、H シーンでは 60）。そこから推論する前に実測すること。
- **`PatchAll(typeof(Plugin))` does not pick up nested patch classes.** Register each one explicitly.
  The source contains a `LateUpdate` prefix, `BaseCameraControlPatch`, that is deliberately left
  unregistered: enabling it would stop `CameraUpdate()` as well, so a freshly written `CamDat` would
  show up late.
  **`PatchAll(typeof(プラグイン))` は入れ子のパッチクラスを拾いません。** 1つずつ明示的に登録すること。ソースにある
  `LateUpdate` の Prefix（`BaseCameraControlPatch`）は、意図して未登録にしています。有効にすると `CameraUpdate()` まで
  止まり、書いたばかりの `CamDat` が遅れて画面に出るためです。
- **A `yield return` inside a `try` with a `catch` does not compile (CS1626).** The coroutines decide
  inside the `try`, store the result in a flag (`needDelay` and similar), and yield outside it. Do not
  "simplify" this.
  **`catch` 付きの `try` の中には `yield return` を書けません（CS1626）。** コルーチンは `try` の中で判定して旗
  （`needDelay` など）に退避し、`try` の外で yield します。この形を「簡単に」しないこと。
- **To line up an IMGUI row, four things must match:** `fontSize`, vertical alignment (Middle), the top
  and bottom `margin`, and an explicit height. The built-in toggle is aligned UpperLeft. Cache `GUIStyle`
  objects instead of creating them every frame.
  **IMGUI の行を揃えるには、4つを揃えます:** `fontSize`・縦の揃え（Middle）・上下の `margin`・明示の高さ。組み込みの
  トグルは UpperLeft 揃えです。`GUIStyle` は毎フレーム作らずにキャッシュすること。
- **The number of `GUILayout` elements must not change between the Layout pass and later passes.**
  Decide anything that adds or removes elements during `EventType.Layout` only. Do not put vertically
  stretching elements in the panel, or the measured height sticks at the window height.
  **`GUILayout` の要素数は、Layout パスと後のパスで変えてはいけません。** 要素を出し入れする判定は
  `EventType.Layout` のときだけ更新すること。パネルに縦に伸びる要素を入れると、測った高さが窓の高さに固着します。
- **`GUI.skin`, `GUI.enabled` and `GUI.backgroundColor` are shared with every plugin.** Restore them in
  `finally`.
  **`GUI.skin`・`GUI.enabled`・`GUI.backgroundColor` は全プラグイン共有です。** `finally` で戻すこと。
- **`Input.mousePosition` stops changing at the screen edge.** Use `Input.GetAxis` for drag amounts.
  **`Input.mousePosition` は画面端で変わらなくなります。** ドラッグの量には `Input.GetAxis` を使うこと。
- **When hiding the pointer, remember `GameCursor.isLock`.** The game's camera hides it too; treating
  that as the state before your drag leaves the pointer hidden afterwards.
  **カーソルを隠すときは `GameCursor.isLock` を加味すること。** ゲームのカメラも隠します。それを「ドラッグ前の状態」と
  みなすと、終わった後もカーソルが消えたままになります。
- **BepInEx keeps the values already in a config file when a default changes.** A new default reaches
  only users whose config file does not contain that entry yet.
  **BepInEx は、既定値を変えても設定ファイルにある値を上書きしません。** 新しい既定値が届くのは、設定ファイルに
  まだその項目が無い利用者だけです。

---

## Building from source / ソースからのビルド

Game and BepInEx assemblies are **not redistributed** in this repository. Copy them into
`Composition Director\lib\` first — see
[`lib/README.md`](Composition%20Director/lib/README.md) for the file list.

ゲーム本体および BepInEx のアセンブリは**同梱していません**。
まず `Composition Director\lib\` へコピーしてください。必要なファイルは
[`lib/README.md`](Composition%20Director/lib/README.md) にあります。

```bash
dotnet build "Composition Director/Composition Director.csproj"
```

Optionally deploy straight into your game folder:
ゲームフォルダへ直接配置する場合:

```bash
dotnet build "Composition Director/Composition Director.csproj" -p:HS2GameDir="D:\Games\HoneySelect2"
```

Target framework is .NET Framework 4.6, C# 7.3. The whole plugin is a single source file.
ターゲットは .NET Framework 4.6 / C# 7.3。実装は単一ソースファイルです。

The move pad image (`Resources/CharaMoveUI.png`) is embedded into the DLL. Build the whole project as
above. A DLL built from the `Compile` target alone has no image, and a normal build right after it can
reuse that DLL unchanged; rebuild with `--no-incremental` in that case. Without the image the pad is
drawn with the letters `XZ` / `Y` / `R` instead.

操作パッドの図柄（`Resources/CharaMoveUI.png`）は DLL に埋め込みます。上のとおりプロジェクト全体をビルドしてください。
`Compile` ターゲットだけで作った DLL には図柄が入らず、その直後の通常のビルドはその DLL をそのまま使うことがあります。
そのときは `--no-incremental` を付けてビルドし直してください。図柄が無いと、パッドは `XZ` / `Y` / `R` の文字で描かれます。

---

## Credits / クレジット

- Design, specification, UI/UX — **isimodaman**
  企画・仕様策定・UI/UX設計 — **いしもだマン**
- Implementation — **Claude (Anthropic)**
  コーディング・実装 — **Claude (Anthropic)**
- Testing — **isimodaman**
  動作確認・テスト — **いしもだマン**

Derived from **Position Keeper for HS2DX v1.1.1** (isimodaman, MIT), previously distributed
through HS2 community uploaders.

**Position Keeper for HS2DX v1.1.1**（いしもだマン作・MIT。以前に HS2 コミュニティのアップローダーで配布）から派生しています。

---

## License / ライセンス

MIT License — see [LICENSE](LICENSE).

Note that this licence covers **this plugin's source code only**. Game assemblies referenced
at build time remain the property of their respective owners and are not covered.

このライセンスが及ぶのは**本プラグインのソースコードのみ**です。
ビルド時に参照するゲーム側アセンブリは各権利者に帰属し、対象外です。
