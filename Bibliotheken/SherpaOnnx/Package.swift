// swift-tools-version: 5.9
import PackageDescription

// Schlankes Paket für die Gerätestimmen (sherpa-onnx 1.13.8 mit onnxruntime 1.28.2).
// Es lädt nur die zwei fertigen Bibliotheken von GitHub und bringt die kleine Swift-Schicht mit.
// Früher hing das ganze Repo k2-fsa/sherpa-onnx als Paket im Projekt. Das zu holen hat bei
// Xcode Cloud bis zu 30 Minuten gedauert, obwohl die App daraus nur diese Teile braucht.
// Neue Version: Adressen und Prüfsummen aus der Package.swift der neuen sherpa-onnx-Version
// übernehmen und Sources/SherpaOnnxShared/SherpaOnnx.swift aus swift-api-examples dort ersetzen.
let package = Package(
  name: "SherpaOnnx",
  platforms: [
    .iOS(.v15)
  ],
  products: [
    .library(name: "sherpa-onnx-shared", targets: ["SherpaOnnxShared"])
  ],
  targets: [
    .binaryTarget(
      name: "SherpaOnnxIOSShared",
      url:
        "https://github.com/k2-fsa/sherpa-onnx/releases/download/xcframework/sherpa-onnx-v1.13.8-ios-shared.xcframework.zip",
      checksum: "449fd0d139ef1efc11f8a202cd47bd6cff448ada1ba289210946bc3f2d65a689"
    ),
    .binaryTarget(
      name: "OnnxruntimeIOSShared",
      url:
        "https://github.com/csukuangfj/onnxruntime-libs/releases/download/v1.28.2/onnxruntime-ios-shared-xcframework-1.28.2.xcframework.zip",
      checksum: "d955b44322de53cc0be60e4939c89e46c2ba9dc0e9eef7f25ec8c73427ac6546"
    ),
    .target(
      name: "SherpaOnnxShared",
      dependencies: [
        "SherpaOnnxIOSShared",
        "OnnxruntimeIOSShared",
      ],
      path: "Sources/SherpaOnnxShared",
      sources: ["SherpaOnnx.swift"],
      linkerSettings: [
        .linkedLibrary("c++")
      ]
    ),
  ]
)
