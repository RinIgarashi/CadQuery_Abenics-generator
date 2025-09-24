# Abenics ジェネレーター

このプロジェクトは、[CadQuery](https://github.com/CadQuery/cadquery) および [cq_gears](https://github.com/meadiode/cq_gears) を使用して、球状歯車・鞍状歯車の3Dモデルを生成します。


## 概要

`scripts/main.py` スクリプトには、以下の歯車を生成するためのロジックが含まれています。
-  **[Spherical Gear](output/spherical_gear.stl):** 球状の歯車。
-  ~~**Cross Spherical Gear:** 交差する球状の歯車。~~
-  **[Monopole Gear](output/monopole_gear.stl):** 球状歯車に噛み合う、鞍状の歯車。

(注: `Cross Spherical Gear` は現在、正常に生成されないため無効化されています。)

生成プロセスでは、球状歯車を作成し、それを回転させ、円筒に対して切削操作を行って鞍状歯車を作成します。

円筒を回転させる際の分割数によっては、切削プロセスに時間がかかる場合があります。

## プレビュー

![preview](image/preview.png)

このプロジェクトでは、Visual Studio Codeの拡張機能である [OCP CAD Viewer](https://marketplace.visualstudio.com/items?itemName=bernhard-42.ocp-cad-viewer) を使用して、生成された3Dモデルをエディタ内で直接プレビューします。
スクリプト内の `show()` 関数が実行されると、ビューアにモデルが表示されます。

## 出力

生成された3Dモデルは、`output/` ディレクトリにSTLファイルとして保存されます。
-   `output/spherical_gear.stl`
-   `output/monopole_gear.stl`

## 参考文献

- [ABENICS: Active Ball Joint Mechanism With Three-DoF Based on Spherical Gear Meshings](https://ieeexplore.ieee.org/document/9415699)
