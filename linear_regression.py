#!/usr/bin/env python3
"""
Linear Regression from CSV
CSVファイルからx, yのデータを読み込んで線形回帰を行うプログラム
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from typing import Tuple
import sys


class LinearRegression:
    """線形回帰クラス"""

    def __init__(self):
        self.slope = None  # 傾き
        self.intercept = None  # 切片

    def fit(self, x: np.ndarray, y: np.ndarray) -> None:
        """
        線形回帰モデルを学習
        y = ax + b の形で最小二乗法により係数を計算

        Args:
            x: 説明変数
            y: 目的変数
        """
        n = len(x)

        # 最小二乗法による係数計算
        # a = (n*Σxy - Σx*Σy) / (n*Σx^2 - (Σx)^2)
        # b = (Σy - a*Σx) / n

        sum_x = np.sum(x)
        sum_y = np.sum(y)
        sum_xy = np.sum(x * y)
        sum_x2 = np.sum(x ** 2)

        self.slope = (n * sum_xy - sum_x * sum_y) / (n * sum_x2 - sum_x ** 2)
        self.intercept = (sum_y - self.slope * sum_x) / n

    def predict(self, x: np.ndarray) -> np.ndarray:
        """
        予測値を計算

        Args:
            x: 説明変数

        Returns:
            予測値
        """
        if self.slope is None or self.intercept is None:
            raise ValueError("モデルが学習されていません。fit()を先に実行してください。")

        return self.slope * x + self.intercept

    def score(self, x: np.ndarray, y: np.ndarray) -> float:
        """
        決定係数R^2を計算

        Args:
            x: 説明変数
            y: 目的変数

        Returns:
            決定係数R^2
        """
        y_pred = self.predict(x)
        ss_total = np.sum((y - np.mean(y)) ** 2)
        ss_residual = np.sum((y - y_pred) ** 2)
        r2 = 1 - (ss_residual / ss_total)
        return r2


def load_data_from_csv(filepath: str) -> Tuple[np.ndarray, np.ndarray]:
    """
    CSVファイルからデータを読み込む

    Args:
        filepath: CSVファイルのパス

    Returns:
        x, y のタプル
    """
    try:
        df = pd.read_csv(filepath)

        # x, y列が存在するか確認
        if 'x' not in df.columns or 'y' not in df.columns:
            raise ValueError("CSVファイルには 'x' と 'y' という列名が必要です。")

        x = df['x'].values
        y = df['y'].values

        return x, y

    except FileNotFoundError:
        print(f"エラー: ファイル '{filepath}' が見つかりません。")
        sys.exit(1)
    except Exception as e:
        print(f"エラー: {e}")
        sys.exit(1)


def plot_regression(x: np.ndarray, y: np.ndarray, model: LinearRegression, save_path: str = None):
    """
    線形回帰の結果をプロット

    Args:
        x: 説明変数
        y: 目的変数
        model: 学習済みの線形回帰モデル
        save_path: 画像の保存パス（Noneの場合は表示のみ）
    """
    plt.figure(figsize=(10, 6))

    # 散布図
    plt.scatter(x, y, alpha=0.6, label='Data points')

    # 回帰直線
    x_line = np.linspace(x.min(), x.max(), 100)
    y_line = model.predict(x_line)
    plt.plot(x_line, y_line, 'r-', linewidth=2, label='Regression line')

    # ラベルとタイトル
    plt.xlabel('x', fontsize=12)
    plt.ylabel('y', fontsize=12)
    plt.title(f'Linear Regression\ny = {model.slope:.4f}x + {model.intercept:.4f}', fontsize=14)
    plt.legend()
    plt.grid(True, alpha=0.3)

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"グラフを '{save_path}' に保存しました。")
    else:
        plt.show()


def main():
    """メイン関数"""
    # コマンドライン引数の確認
    if len(sys.argv) < 2:
        print("使用方法: python linear_regression.py <csv_file_path> [output_image_path]")
        print("例: python linear_regression.py data.csv")
        print("例: python linear_regression.py data.csv result.png")
        sys.exit(1)

    csv_file = sys.argv[1]
    output_image = sys.argv[2] if len(sys.argv) > 2 else None

    # データ読み込み
    print(f"CSVファイルを読み込んでいます: {csv_file}")
    x, y = load_data_from_csv(csv_file)
    print(f"データ数: {len(x)}")

    # 線形回帰モデルの学習
    print("\n線形回帰を実行中...")
    model = LinearRegression()
    model.fit(x, y)

    # 結果表示
    print("\n=== 結果 ===")
    print(f"回帰式: y = {model.slope:.6f}x + {model.intercept:.6f}")
    print(f"傾き (slope): {model.slope:.6f}")
    print(f"切片 (intercept): {model.intercept:.6f}")

    # 決定係数R^2の計算
    r2 = model.score(x, y)
    print(f"決定係数 R²: {r2:.6f}")

    # グラフ表示/保存
    print("\nグラフを生成中...")
    plot_regression(x, y, model, output_image)

    print("\n完了しました！")


if __name__ == "__main__":
    main()
