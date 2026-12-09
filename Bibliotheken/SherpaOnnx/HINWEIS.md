# Gerätestimmen: Bibliothek

`Sources/SherpaOnnxShared/SherpaOnnx.swift` stammt unverändert aus sherpa-onnx 1.13.8
(`swift-api-examples/SherpaOnnx.swift`, https://github.com/k2-fsa/sherpa-onnx, Apache-Lizenz 2.0,
Copyright Xiaomi Corporation). Die zwei Bibliotheken lädt Xcode beim Bauen als fertige Pakete
von den Veröffentlichungen bei GitHub, mit fester Prüfsumme (siehe `Package.swift`).

Warum hier und nicht als Paket von GitHub: Das ganze Repo von sherpa-onnx zu holen hat bei
Xcode Cloud bis zu 30 Minuten gedauert. So werden nur noch die zwei Bibliotheken geladen.
