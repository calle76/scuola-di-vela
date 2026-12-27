#!/bin/bash
# Unisce src/ e three.js in altura.js. Uso: bash costruisci.sh CARTELLA (che contiene esb/ e three/, i pacchetti npm @esbuild/linux-x64 0.28.2 e three 0.188.0)
set -e
P="$(cd "$1" && pwd)"; cd "$(dirname "$0")"
"$P/esb/bin/esbuild" src/main.js --bundle --minify --format=iife --target=es2020 --charset=utf8 --alias:three="$P/three/build/three.module.js" \
  --alias:three/examples/jsm/controls/OrbitControls.js="$P/three/examples/jsm/controls/OrbitControls.js" --banner:js="/* contiene three.js r188, licenza MIT: LICENZA-three.txt */" --outfile=altura.js
