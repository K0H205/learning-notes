# python-harness

- Python の基本を「動かし・守り・再現する枠組み（ハーネス）」の観点でまとめた
- venv でプロジェクトごとに環境を隔離する（activate は PATH の先頭に足すだけ。`.venv/` は git に入れず作り直せる）。依存は `python -m pip` で入れる
- `pyproject.toml` に名前・Pythonバージョン・依存・pytest/ruff の設定を集める
- 実行は `python -m パッケージ` と `if __name__ == "__main__":` が入口
- pytest でテスト、ruff で lint/整形。手順を段階ごとに確認できるデモ付き

- タグ: python, venv, pytest, tooling
- 作成日: 2026-12-12
