# robosys2026
ロボットシステム学2026の課題2提出用のリポジトリ

# hand_gesture_pkg
![test](https://github.com/keiji-sunnyrain/robosys2026/actions/workflows/test.yml/badge.svg)<br>
カメラから取得した指定の手のジェスチャーを見分けてくれるサービスです。<br>
(すみません、ぜんぜん間に合いませんでした)<br>

# 使い方(Ubuntuなど):
ターミナル1:`$ ros2 run v4l2_camera v4l2_camera_node`(例)<br>
- 使用したいカメラから画像を読み込むノードを起動。出力トピックが`sensor_msgs.msg`の`Image`であれば基本入力に使用可能。<br>
ターミナル2:`$ ros2 run gesture_recognition gesture_node --ros-args -p model_path:=/path/to/gesture_recognizer.task -r image_raw:=/image_raw`<br>
- ジェスチャー認識ノードの起動。<br>
ターミナル3:`$ ros2 service call /get_gesture gesture_interfaces/srv/GetGesture`<br>
- 現在認識しているジェスチャーを手動確認。

# 使い方(WSL):
WSLで試す場合は直接カメラの情報を得ることは難しいため、

# 実行例:
単一のコマンドのみで実行<br>
- 実行例1: `$ ./bigprint 32 abc`<br>

# 利用用途例:
・カウントダウンの表示<br>
・強調したい文字の表示<br>
・アスキーアートでの文書作成<br>

# セットアップ:
このコマンドの使用には`bigprint`と`letter_data.py`のファイルをダウンロードし<br>
`$ chmod +x bigprint`<br>
などでパーミッションを付与してください。
また、実行する時は必ず`bigprint`だけでなく`letter_data.py`もダウンロードし同じディレクトリ内に入れてください。

## 必要なソフトウェア
- Python
  - テスト済みバージョン: 3.10〜3.14

## テスト環境
- Ubuntu 24.04 LTS

## ライセンス
- このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。
- このパッケージの構成やコードの一部は下記のスライド（CC BY-SA 4.0 by Taro Suzuki）のものを、
  本人の許可を得て自身の著作としたものです。
    - https://github.com/tarolab-cit/lectures/tree/main/robosys2026
- © 2026 Keiji Fujie

