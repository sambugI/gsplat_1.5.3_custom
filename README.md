# gsplat_custom

Los códigos principales se encuentran en los notebookds de google colab en este repositorio. El código Proyecto_Gaussian_splatting_Versión_default permite instalar el paquete, descargar el dataset Mip-Nerf360 y correr las evaluaciones del código. Para correr adecuadamente el código, se debe cambiar simple_trainer.py por la versión simple_trainer_modificado.py. Para acceder al dataset personal, se debe ir al siguiente link propio del proyecto con los resultados y datos: https://drive.google.com/drive/folders/1hHHfifZ6O0gegIvfAFL5iH-JMq4RHkN5?usp=sharing. Para reproducir el código de sin poda y sin densificación, se deben cambiar simple_trainer.py dentro de google colab por simple_trainer_sin_poda.py y simple_trainer_sin_densificar.py, respectivamente.

El código con la versión compacta de las gaussianas se encuentra en el notebook Proyecto_Gaussian_splatting_Versión_custom. Para esto, se descargan los códigos modificados de gsplat_1.5.3_custom
/gsplat/rendering.py y dentro de gsplat_1.5.3_custom/gsplat/cuda/csrc en Rasterization.h, Rasterization.cpp y RasterizeToPixels3DGSFwd.cu. Los otros códigos creados corresponden a extract_fotos.py y reduced_dataset.py dentro de la carpeta: gsplat_1.5.3_custom/dataset_propio. Estos se usaron para obtener imágenes a partir del dataset propio y para crear el dataset reducido, respectivamente.

## Procedencia de los códigos

| Archivo / componente | Procedencia | Descripción |
|---|---|---|
| `Proyecto_Gaussian_splatting_Versión_default` | Nuevo | Notebook de instalación, descarga de Mip-NeRF 360 y evaluación de GSplat. |
| `simple_trainer.py` | Original | Script de entrenamiento de GSplat. |
| `simple_trainer_modificado.py` | Modificado | Permite reanudar entrenamientos desde checkpoints. |
| `simple_trainer_sin_poda.py` | Modificado | Desactiva la poda durante el entrenamiento. |
| `simple_trainer_sin_densificar.py` | Modificado | Desactiva la densificación durante el entrenamiento. |
| `Proyecto_Gaussian_splatting_Versión_custom` | Nuevo | Notebook para ejecutar los experimentos de compactación de gaussianas. |
| `gsplat/rendering.py` | Modificado | Recupera las contribuciones de las gaussianas durante el renderizado. |
| `Rasterization.h` | Modificado | Adaptación de la interfaz del rasterizador CUDA. |
| `Rasterization.cpp` | Modificado | Adaptación de la implementación C++ del rasterizador. |
| `RasterizeToPixels3DGSFwd.cu` | Modificado | Almacena las contribuciones de las gaussianas durante la rasterización. |
| `extract_fotos.py` | Nuevo | Extrae imágenes del video del dataset propio. |
| `reduced_dataset.py` | Nuevo | Genera datasets reducidos mediante selección de imágenes. |


## gsplat

[![Core Tests.](https://github.com/nerfstudio-project/gsplat/actions/workflows/core_tests.yml/badge.svg?branch=main)](https://github.com/nerfstudio-project/gsplat/actions/workflows/core_tests.yml)
[![Docs](https://github.com/nerfstudio-project/gsplat/actions/workflows/doc.yml/badge.svg?branch=main)](https://github.com/nerfstudio-project/gsplat/actions/workflows/doc.yml)

[http://www.gsplat.studio/](http://www.gsplat.studio/)

gsplat is an open-source library for CUDA accelerated rasterization of gaussians with python bindings. It is inspired by the SIGGRAPH paper [3D Gaussian Splatting for Real-Time Rendering of Radiance Fields](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/), but we’ve made gsplat even faster, more memory efficient, and with a growing list of new features! 

<div align="center">
  <video src="https://github.com/nerfstudio-project/gsplat/assets/10151885/64c2e9ca-a9a6-4c7e-8d6f-47eeacd15159" width="100%" />
</div>

## News

[May 2025] Arbitrary batching (over multiple scenes and multiple viewpoints) is supported now!! Checkout [here](docs/batch.md) for more details! Kudos to [Junchen Liu](https://junchenliu77.github.io/).

[May 2025] [Jonathan Stephens](https://x.com/jonstephens85) makes a great [tutorial video](https://www.youtube.com/watch?v=ACPTiP98Pf8) for Windows users on how to install gsplat and get start with 3DGUT.

[April 2025] [NVIDIA 3DGUT](https://research.nvidia.com/labs/toronto-ai/3DGUT/) is now integrated in gsplat! Checkout [here](docs/3dgut.md) for more details. [[NVIDIA Tech Blog]](https://developer.nvidia.com/blog/revolutionizing-neural-reconstruction-and-rendering-in-gsplat-with-3dgut/) [[NVIDIA Sweepstakes]](https://www.nvidia.com/en-us/research/3dgut-sweepstakes/)

## Installation

**Dependence**: Please install [Pytorch](https://pytorch.org/get-started/locally/) first.

The easiest way is to install from PyPI. In this way it will build the CUDA code **on the first run** (JIT).

```bash
pip install gsplat
```

Alternatively you can install gsplat from source. In this way it will build the CUDA code during installation.

```bash
pip install git+https://github.com/nerfstudio-project/gsplat.git
```

We also provide [pre-compiled wheels](https://docs.gsplat.studio/whl) for both linux and windows on certain python-torch-CUDA combinations (please check first which versions are supported). Note this way you would have to manually install [gsplat's dependencies](https://github.com/nerfstudio-project/gsplat/blob/6022cf45a19ee307803aaf1f19d407befad2a033/setup.py#L115). For example, to install gsplat for pytorch 2.0 and cuda 11.8 you can run
```
pip install ninja numpy jaxtyping rich
pip install gsplat --index-url https://docs.gsplat.studio/whl/pt20cu118
```

To build gsplat from source on Windows, please check [this instruction](docs/INSTALL_WIN.md).

## Evaluation

This repo comes with a standalone script that reproduces the official Gaussian Splatting with exactly the same performance on PSNR, SSIM, LPIPS, and converged number of Gaussians. Powered by gsplat’s efficient CUDA implementation, the training takes up to **4x less GPU memory** with up to **15% less time** to finish than the official implementation. Full report can be found [here](https://docs.gsplat.studio/main/tests/eval.html).

```bash
cd examples
pip install -r requirements.txt
# download mipnerf_360 benchmark data
python datasets/download_dataset.py
# run batch evaluation
bash benchmarks/basic.sh
```

## Examples

We provide a set of examples to get you started! Below you can find the details about
the examples (requires to install some exta dependencies via `pip install -r examples/requirements.txt`)

- [Train a 3D Gaussian splatting model on a COLMAP capture.](https://docs.gsplat.studio/main/examples/colmap.html)
- [Fit a 2D image with 3D Gaussians.](https://docs.gsplat.studio/main/examples/image.html)
- [Render a large scene in real-time.](https://docs.gsplat.studio/main/examples/large_scale.html)


## Development and Contribution

This repository was born from the curiosity of people on the Nerfstudio team trying to understand a new rendering technique. We welcome contributions of any kind and are open to feedback, bug-reports, and improvements to help expand the capabilities of this software.

This project is developed by the following wonderful contributors (unordered):

- [Angjoo Kanazawa](https://people.eecs.berkeley.edu/~kanazawa/) (UC Berkeley): Mentor of the project.
- [Matthew Tancik](https://www.matthewtancik.com/about-me) (Luma AI): Mentor of the project.
- [Vickie Ye](https://people.eecs.berkeley.edu/~vye/) (UC Berkeley): Project lead. v0.1 lead.
- [Matias Turkulainen](https://maturk.github.io/) (Aalto University): Core developer.
- [Ruilong Li](https://www.liruilong.cn/) (UC Berkeley): Core developer. v1.0 lead.
- [Justin Kerr](https://kerrj.github.io/) (UC Berkeley): Core developer.
- [Brent Yi](https://github.com/brentyi) (UC Berkeley): Core developer.
- [Zhuoyang Pan](https://panzhy.com/) (ShanghaiTech University): Core developer.
- [Jianbo Ye](http://www.jianboye.org/) (Amazon): Core developer.

We also have a white paper with about the project with benchmarking and mathematical supplement with conventions and derivations, available [here](https://arxiv.org/abs/2409.06765). If you find this library useful in your projects or papers, please consider citing:

```
@article{ye2025gsplat,
  title={gsplat: An open-source library for Gaussian splatting},
  author={Ye, Vickie and Li, Ruilong and Kerr, Justin and Turkulainen, Matias and Yi, Brent and Pan, Zhuoyang and Seiskari, Otto and Ye, Jianbo and Hu, Jeffrey and Tancik, Matthew and Angjoo Kanazawa},
  journal={Journal of Machine Learning Research},
  volume={26},
  number={34},
  pages={1--17},
  year={2025}
}
```

We welcome contributions of any kind and are open to feedback, bug-reports, and improvements to help expand the capabilities of this software. Please check [docs/DEV.md](docs/DEV.md) for more info about development.
