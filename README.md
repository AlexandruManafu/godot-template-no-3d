# Custom web export template (size-optimized)

The stock Godot web template ships the whole engine (~40 MB `.wasm`).
`custom.py` compiles a 2D-only release template without 3D, XR, networking, etc.
The built zip is committed here: `godot.web.template_release.wasm32.nothreads.zip`.

## Rebuild (Windows, PowerShell)

Needs: Python, `pip install scons`, git. Build on a machine with plenty of RAM (LTO).
Takes ~15–45 min; the final link sits on one line for a while — that's normal.

```powershell
# 1. Emscripten (one-time install; the env step is needed in every new terminal)
git clone https://github.com/emscripten-core/emsdk.git E:\Projects\emsdk
Set-ExecutionPolicy -Scope Process Bypass
E:\Projects\emsdk\emsdk install 4.0.11
E:\Projects\emsdk\emsdk activate 4.0.11
E:\Projects\emsdk\emsdk_env.ps1
emcc --version   # must print 4.0.11

# 2. Engine source — same version as the editor
git clone --depth 1 --branch 4.7-stable https://github.com/godotengine/godot.git
cd godot

# 3. Build
scons profile=<path-to-repo>\web-template\custom.py target=template_release
```

Output: `godot\bin\godot.web.template_release.wasm32.nothreads.zip` → copy it into this folder.

## Use it

Project → Export → Web → Options → Custom Template → **Release** = the zip in this folder.
Export with **"Export With Debug" unticked** (or `--export-release "Web" web/index.html`).

## When to rebuild

- Upgrading Godot (template must match the editor version: change `4.7-stable`).
- Game starts using something `custom.py` disables (3D, MSDF fonts, WebSocket, complex-script text...).
  Missing features show up as "class not found" errors in the browser console.

## Troubleshooting

- `Invalid target platform "web"` → `emcc` not on PATH in this terminal; rerun the emsdk env step.
- `running scripts is disabled` → `Set-ExecutionPolicy -Scope Process Bypass`.
