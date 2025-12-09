# Linear Regression from CSV

CSVファイルからx, yのデータを読み込んで線形回帰を行うPythonプログラムです。

## 機能

- CSVファイルからデータを読み込み
- 最小二乗法による線形回帰の実行
- 決定係数(R²)の計算
- 散布図と回帰直線の可視化
- 結果のグラフを画像ファイルとして保存

## 必要な環境

- Python 3.7以上
- 必要なパッケージ:
  - numpy
  - pandas
  - matplotlib

## インストール

依存パッケージをインストールします：

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本的な使い方

```bash
python linear_regression.py <csv_file_path>
```

### グラフを画像ファイルとして保存

```bash
python linear_regression.py <csv_file_path> <output_image_path>
```

### 例

サンプルデータを使用する場合：

```bash
python linear_regression.py sample_data.csv
```

結果をPNG画像として保存する場合：

```bash
python linear_regression.py sample_data.csv result.png
```

## CSVファイルの形式

CSVファイルは以下の形式である必要があります：

```csv
x,y
1,2.1
2,4.3
3,5.9
4,8.2
5,10.1
```

- 1行目にヘッダーとして `x` と `y` の列名が必要です
- 2行目以降にデータを記述します

## 出力例

```
CSVファイルを読み込んでいます: sample_data.csv
データ数: 15

線形回帰を実行中...

=== 結果 ===
回帰式: y = 1.996429x + 0.142857
傾き (slope): 1.996429
切片 (intercept): 0.142857
決定係数 R²: 0.999524

グラフを生成中...
完了しました！
```

## プログラムの詳細

### LinearRegressionクラス

線形回帰を実行するクラスです。

- `fit(x, y)`: 最小二乗法でモデルを学習
- `predict(x)`: 学習したモデルで予測
- `score(x, y)`: 決定係数R²を計算

### アルゴリズム

最小二乗法を使用して、以下の式で係数を計算します：

```
y = ax + b

a = (n*Σxy - Σx*Σy) / (n*Σx² - (Σx)²)
b = (Σy - a*Σx) / n
```

決定係数R²は以下の式で計算します：

```
R² = 1 - (SS_residual / SS_total)
```

## ライセンス

MIT License
