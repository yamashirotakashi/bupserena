# BupSerena コードスタイル・規約

## 基本規約
- **行長**: 88文字以下
- **インデント**: スペース4つ
- **命名**: snake_case（変数・関数）、PascalCase（クラス）
- **型ヒント**: 必須（strict mode）
- **ドキュメント**: docstring必須（特にパブリック要素）

## Ruff設定
```
select = ["E", "W", "F", "I", "B", "C4", "UP", "C90"]
ignore = ["E501"]  # 行長はline-lengthで制御
max-complexity = 8  # Phase 0では特に厳格
```

## MyPy設定
```
strict = true
disallow_untyped_defs = true
disallow_incomplete_defs = true
warn_return_any = true
```

## テスト規約
- **pytest markers**: unit, integration, slow, mcp
- **テストファイル**: test_*.py
- **テストクラス**: Test*
- **テスト関数**: test_*
- **coverage**: src/bupserena対象、90%以上推奨

## データクラス規約
- **Pydantic BaseModel継承**
- **Field()でバリデーション定義**
- **@field_validator使用**
- **__eq__, __hash__, __str__, __repr__実装**