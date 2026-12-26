# Python environments

The [STEP environment](step/environment.yml) specifies Python and pythonocc. Use a matching explicit lock for Intel macOS or x86-64 Linux. The [DXF requirements](dxf/requirements.txt) pin the drawing dependencies for Python 3.12.

From vulund-dev, for example on Intel macOS with micromamba installed:

```sh
micromamba create -y -p "$PWD/.local/cad-env" -f environments/step/darwin-x64.explicit.txt
```

Use `environments/step/linux-amd64.explicit.txt` on Linux x86-64. For a combined geometry check, provide ezdxf from the DXF environment. Cloud's preview tests also use Pillow. Keep generated environments under `.local/`.
