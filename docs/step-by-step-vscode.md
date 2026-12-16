# Guia prático: levar o Espresso3D do GitHub ao VS Code

Este roteiro parte do estado atual do repositório: o código foi escrito, mas ainda não foi instalado nem executado em um computador. O objetivo é descobrir, em etapas pequenas, o que já funciona e o que precisa de correção.

> **Importante:** o repositório já contém a interface, o pipeline, três adaptadores de motores 3D, exportação e testes. Não comece reescrevendo tudo. Primeiro execute a aplicação sem motor; depois valide um motor de cada vez.

## Roadmap

- [x] 1. Preparar o computador
- [x] 2. Baixar o repositório e abrir no VS Code
- [x] 3. Criar um ambiente isolado
- [x] 4. Instalar o projeto e abrir a interface
- [x] 5. Rodar a verificação automatizada
- [x] 6. Habilitar a RTX 3060 no PyTorch
- [x] 7. Instalar e testar um único motor
- [ ] 8. Implementar o que falta depois da primeira geração
- [ ] 9. Registrar o que foi confirmado

## Seu computador e o primeiro motor

A configuração registrada para seu notebook é Windows 11, NVIDIA GeForce RTX 3060 Laptop com 6 GB de VRAM e 16 GB de RAM. Para a primeira tentativa, escolha **TripoSR**: o projeto o indica para GPUs a partir de 4 GB. O Stable Fast 3D declara 6 GB como mínimo, então pode ficar sem margem de memória. O InstantMesh pede 8 GB ou mais.

A geração real exige PyTorch com CUDA e os pesos do motor. A interface pode abrir antes disso, mas abrir a interface não prova que a geração funciona.

## 1. Preparar o computador ✅

Instale:

1. [Git for Windows](https://git-scm.com/download/win).
2. [Visual Studio Code](https://code.visualstudio.com/).
3. No VS Code, as extensões **Python** e **Pylance**, publicadas pela Microsoft.
4. Python 3.11 de 64 bits. O projeto declara Python 3.10 ou superior; 3.11 é um ponto de partida conservador para dependências de visão computacional.

Abra o PowerShell e confirme as instalações:

```powershell
git --version
py --list
nvidia-smi
```

Se o repositório continuar privado, entre no GitHub pelo navegador e autorize o Git Credential Manager quando o Git solicitar. Não coloque senha ou token dentro do endereço do clone.

## 2. Baixar o repositório e abrir no VS Code ✅

No PowerShell, vá para a pasta onde guarda projetos e execute:

```powershell
git clone https://github.com/lianeheidemann/espresso-3d.git
cd espresso-3d
code .
```

Se `code .` não for reconhecido, abra o VS Code pelo menu Iniciar e use **File > Open Folder...** para selecionar a pasta `espresso-3d`.

Antes de alterar arquivos, crie uma branch para o trabalho:

```powershell
git switch -c test/primeira-execucao
```

No VS Code, confira a árvore do projeto. O código Python está em `src/espresso3d/`; os testes estão em `tests/`.

## 3. Criar um ambiente isolado ✅

No terminal integrado do VS Code (**Terminal > New Terminal**), confirme que o terminal é PowerShell e rode:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip install --upgrade pip
```

O terminal deve mostrar `.venv` no início da linha e Python 3.11.x. Se o PowerShell bloquear a ativação, libere-a apenas para esta janela:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

No VS Code, pressione **Ctrl+Shift+P**, escolha **Python: Select Interpreter** e selecione o Python dentro de `espresso-3d\.venv`. Isso evita instalar pacotes em outro Python do computador.

## 4. Instalar o projeto e abrir apenas a interface ✅

Com o ambiente ativo:

```powershell
python -m pip install -e ".[dev]"
python -m espresso3d
```

A instalação editável registra o pacote que mora em `src/`. O servidor deve informar o endereço local `http://localhost:7860`; abra esse endereço no navegador.

`http://localhost:7860` não é um site hospedado: é um servidor local que o
próprio comando `python -m espresso3d` inicia na sua máquina, e a página só
funciona enquanto esse comando continua rodando naquele terminal. Se você
fechar o terminal, apertar **Ctrl+C**, fechar o VS Code, ou colocar o
computador para dormir/desligar, o servidor para e a página no navegador fica
em branco ou para de responder — reabrir a aba não resolve. Para usar de
novo, rode `python -m espresso3d` outra vez (com o ambiente virtual ativo) e
abra `http://localhost:7860` de novo. Mantenha esse terminal aberto e
rodando enquanto estiver usando a interface.

Nesta primeira etapa, confira somente se:

- a interface abre sem traceback no terminal;
- as abas são renderizadas;
- o cabeçalho informa GPU, Blender e Ollama;
- você consegue parar o servidor com **Ctrl+C**.

Sem PyTorch com CUDA e sem um motor instalado, ainda é esperado que a criação 3D não funcione. Não instale Blender, Ollama, SAM, UniRig ou ESRGAN ainda; eles são opcionais para o primeiro modelo.

## 5. Rodar a verificação automatizada existente ✅

O repositório já tem testes para configuração, registro de motores, exportação, redução de polígonos, biblioteca, parser do agente e validação de pose. Execute-os antes de começar a mudar o código:

```powershell
python -m pytest -q
```

Se algum teste falhar, copie o primeiro traceback completo e registre:

- comando executado;
- versão do Python (`python --version`);
- versão do pacote que falhou;
- se o ambiente `.venv` estava ativo.

Corrija uma falha por vez e rode o comando novamente. Não apague testes para fazer a execução ficar verde.

## 6. Habilitar a RTX 3060 no PyTorch ✅

Primeiro confira se o driver NVIDIA está funcionando:

```powershell
nvidia-smi
```

Em seguida, abra o [seletor oficial de instalação do PyTorch](https://pytorch.org/get-started/locally/) e escolha **Windows**, **Pip**, **Python** e uma opção **CUDA**. Copie para o terminal o comando gerado pelo seletor. O guia antigo do repositório mostra um comando CUDA 12.4; confira o seletor atual antes de usar esse comando — ele muda com o tempo.

Valide a instalação:

```powershell
python -c "import torch; print('PyTorch:', torch.__version__); print('CUDA disponível:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'não detectada')"
```

Para prosseguir com geração acelerada, o resultado precisa indicar `CUDA disponível: True` e identificar a RTX 3060. Se aparecer `False`, pare aqui: confira se o terminal está usando o interpretador de `.venv` e reinstale PyTorch pelo seletor oficial. O comando `nvidia-smi` funcionar, sozinho, não prova que o PyTorch instalado consegue usar CUDA.

**Resultado observado em 2026-12-16**, neste computador (Windows, RTX 3060 Laptop, driver com `CUDA UMD Version: 13.3`): o seletor oficial ofereceu CUDA 13.2 e 13.4 para Stable (2.15.0); como o driver relata suporte até 13.3, foi escolhido CUDA 13.2 em vez da opção mais nova. Comando executado:

```powershell
pip3 install torch torchvision --index-url https://download.pytorch.org/whl/cu132
```

Saída da validação:

```text
PyTorch: 2.15.0+cu132
CUDA disponível: True
GPU: NVIDIA GeForce RTX 3060 Laptop GPU
```

O download do wheel do `torch` tem cerca de 2,1 GB; confira espaço livre em disco antes de instalar (neste computador, o disco C: ficou em 98% de uso, com 11 GB livres, após a instalação). Isso confirma que o PyTorch enxerga a GPU — a geração 3D pelos motores (etapa 7) ainda não foi testada nesta máquina.

## 7. Instalar e testar um único motor ✅

Comece pelo **TripoSR**. **O comando do README antigo (`pip install git+https://github.com/VAST-AI-Research/TripoSR.git`) não funciona** — esse repositório não tem `setup.py`/`pyproject.toml`, então o pip recusa a instalação. O método real, testado neste guia:

1. **Clone o TripoSR fora da pasta do projeto** (pasta irmã, não dentro de `espresso-3d`, para não misturar os dois repositórios Git):
   ```powershell
   cd ..
   git clone https://github.com/VAST-AI-Research/TripoSR.git
   ```

2. **Compile o `torchmcubes` (dependência nativa) sem precisar do CUDA Toolkit.** O PyTorch instalado no passo 6 já é uma build CUDA, e o CMake do próprio PyTorch exige um CUDA Toolkit completo e funcional para compilar qualquer extensão nativa contra ele — mesmo quando a extensão (como o `torchmcubes`) só precisa da CPU. Para evitar esse problema, construa o pacote contra um PyTorch CPU-only descartável, depois instale o `.whl` resultante no `.venv` do projeto:
   ```powershell
   py -3.11 -m venv $env:TEMP\mcubes_cpu_venv
   & $env:TEMP\mcubes_cpu_venv\Scripts\python.exe -m pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
   & $env:TEMP\mcubes_cpu_venv\Scripts\python.exe -m pip install scikit-build-core cmake ninja "pybind11[global]"
   & $env:TEMP\mcubes_cpu_venv\Scripts\python.exe -m pip wheel --no-build-isolation --no-deps -w $env:TEMP\mcubes_wheel "git+https://github.com/tatsy/torchmcubes.git"
   .\.venv\Scripts\python.exe -m pip install $env:TEMP\mcubes_wheel\torchmcubes-*.whl
   ```
   Isso produz um `torchmcubes` que roda a extração de malha (marching cubes) na CPU — mais lento que uma build CUDA, mas correto, e sem precisar instalar o CUDA Toolkit. A inferência da rede neural do TripoSR continua na GPU normalmente.

3. **Instale as demais dependências do TripoSR no `.venv` do projeto, sem usar `pip install -r requirements.txt` direto** — esse arquivo fixa versões antigas (`Pillow==10.1.0`, `trimesh==4.0.5`, `transformers==4.35.0` etc.) que rebaixariam pacotes que o próprio Espresso3D já usa em versões mais novas (Gradio, Pillow, trimesh, huggingface-hub). Em vez disso, instale sem fixar essas versões:
   ```powershell
   .\.venv\Scripts\python.exe -m pip install omegaconf einops transformers rembg huggingface-hub "imageio[ffmpeg]" xatlas moderngl onnxruntime
   ```
   **Atenção:** o checkpoint publicado do TripoSR (`stabilityai/TripoSR`) foi salvo com uma versão antiga da biblioteca `transformers`, cujo `ViTModel` usava nomes de camada diferentes dos usados pelas versões atuais (`transformers` 5.x renomeou `encoder.layer.N.attention.attention.{query,key,value}` para `layers.N.attention.{q_proj,k_proj,v_proj,o_proj}`, e `intermediate.dense`/`output.dense` para `mlp.fc1`/`mlp.fc2`). Sem ajuste, `model.load_state_dict(ckpt)` falha com dezenas de chaves ausentes/inesperadas. A correção fica só no repositório clonado do TripoSR (não no código do Espresso3D): adicione uma função de remapeamento de chaves em `tsr/system.py`, chamada antes de `model.load_state_dict(ckpt)` em `TSR.from_pretrained`.

4. **Torne o pacote `tsr` importável no `.venv` do projeto** com um arquivo `.pth` (o TripoSR não tem empacotamento, então `pip install -e` não funciona nele):
   ```powershell
   $sitePackages = .\.venv\Scripts\python.exe -c "import site; print(site.getsitepackages()[0])"
   "C:\caminho\completo\para\TripoSR" | Out-File -Encoding ascii "$sitePackages\triposr.pth"
   ```

Com isso pronto, feche e reabra o app no mesmo terminal. Na aba **Image → 3D**, escolha **TripoSR** explicitamente, carregue uma imagem simples de um objeto com fundo limpo e mantenha as opções básicas:

- uma imagem por vez;
- textura ligada;
- divisão em partes desligada;
- pose desligada;
- exportação `.glb`.

Clique em **Generate 3D model**. Na primeira execução, o motor baixa os pesos (TripoSR: ~1,7 GB; modelo de remoção de fundo do `rembg`: ~1 GB) e isso pode levar alguns minutos; aguarde e confira o terminal. Quando concluir, verifique se o arquivo aparece na interface e foi criado em `outputs/`. Abra o GLB no visualizador e importe-o no Blender ou em outro visualizador 3D para confirmar escala, geometria e textura.

Se a VRAM acabar, tente uma imagem menor e mantenha somente uma geração ativa. Registre o erro exato antes de alterar opções ou dependências.

**Resultado observado em 2026-12-16** (Windows 11, RTX 3060 Laptop 6 GB, Python 3.11.9, PyTorch 2.15.0+cu132): seguindo os quatro passos acima — sem instalar o CUDA Toolkit — o motor TripoSR gerou um modelo real a partir de `examples/chair.png` do próprio repositório do TripoSR, tanto pelo script `run.py` do TripoSR quanto pela aba **Image → 3D** do Espresso3D. Pela interface do Espresso3D: `engine: tripo_sr`, `faces: 3999`, `parts: 1`, `duration_s: 37.8`, `warnings: []`, arquivo `model.glb` (72 896 bytes) criado em `outputs/<timestamp>_model/`, confirmado por leitura direta do disco e do `meta.json` gerado. O `torchmcubes` CPU-only emite um aviso esperado ("torchmcubes was built without CUDA support...") e continua corretamente. Espaço em disco: a instalação completa (TripoSR clonado, dependências, pesos baixados) consumiu a maior parte dos ~13 GB livres que havia antes de começar — se o disco estiver muito cheio, libere espaço antes de repetir estes passos.

**Bug real encontrado depois, corrigido em 2026-12-16:** o adaptador
`src/espresso3d/engines/tripo_sr.py` do Espresso3D não fazia remoção de fundo
antes de passar a imagem para o TripoSR. O `examples/chair.png` usado no teste
acima já vem sem fundo (pronto para o modelo), então o teste passou mesmo
sem essa etapa. Com uma foto real de fundo branco liso (um boneco de vinil),
o resultado foi uma malha errada — uma "lâmina" fina sem relação com a
imagem — porque o TripoSR interpretou o fundo branco como parte do objeto.
O próprio `run.py` do TripoSR sempre roda `rembg` (remoção de fundo) e
recorte do primeiro plano antes de gerar; o adaptador do Espresso3D agora
reproduz exatamente esse pré-processamento
(`remove_background` + `resize_foreground`, mais o composite sobre fundo
cinza 0.5 que o TripoSR espera). Depois da correção, a mesma foto do boneco
de vinil gerou uma malha correta e reconhecível (corpo redondo, braços,
óculos), testada tanto com 4 000 polígonos/"High Detail" (3 999 faces, 51,6s)
quanto com 20 000 polígonos/"Smart Topology" (19 999 faces, 50,9s), as duas
pela aba **Image → 3D** do app de verdade.

### Stable Fast 3D

Depois do TripoSR, o segundo motor instalado e testado foi o **Stable Fast 3D**.
**O comando documentado antes em `stable_fast_3d.py` e no README
(`pip install git+https://github.com/Stability-AI/stable-fast-3d.git`) também
não funciona** — esse repositório não tem `setup.py`/`pyproject.toml` na
raiz. O método real, testado neste guia:

1. **Clone como pasta irmã** do projeto (fora de `espresso-3d`):
   ```powershell
   cd ..
   git clone https://github.com/Stability-AI/stable-fast-3d.git
   ```

2. **Instale as dependências que faltam sem fixar as versões antigas** do
   `requirements.txt` do repositório (que rebaixariam `transformers`,
   `huggingface-hub`, `trimesh` e `numpy` já usados pelo Espresso3D, do mesmo
   jeito que aconteceu com o TripoSR):
   ```powershell
   .\.venv\Scripts\python.exe -m pip install jaxtyping open_clip_torch gpytoolbox pynanoinstantmeshes
   ```

3. **Compile as duas extensões C++** (`texture_baker/`, `uv_unwrapper/`) de
   dentro da pasta clonada, com o ambiente MSVC ativado
   (`vcvars64.bat`) e `USE_CUDA=0` explícito (veja o bug de CUDA abaixo):
   ```powershell
   $env:USE_CUDA = "0"
   .\.venv\Scripts\python.exe -m pip install --no-build-isolation --no-deps ".\texture_baker" ".\uv_unwrapper"
   ```
   Ao contrário do esperado pelo próprio README do Stable Fast 3D (que
   descreve o suporte a Windows como "experimental"), as flags de
   GCC/Clang nos `setup.py` dessas pastas (`-fopenmp`, `-march=native`) não
   precisaram de ajuste: o MSVC do PyTorch 2.15 as tolera.

4. **Torne o pacote `sf3d` importável** no `.venv` do projeto com um arquivo
   `.pth`, do mesmo jeito que foi feito para o `tsr` do TripoSR.

5. **Peça acesso aos pesos gated no Hugging Face** e configure o token: veja
   a seção ["3D generation" do README](../README.md#3d-generation) para o
   passo a passo completo do `.env`/`HF_TOKEN`.

**Quatro bugs reais encontrados e corrigidos (2026-12-16)**, nenhum deles no
código do Espresso3D exceto o último:

1. `transformers>=5` removeu `find_pruneable_heads_and_indices`,
   `prune_linear_layer` e `PreTrainedModel.get_head_mask` — o `dinov2.py`
   vendorizado pelo Stable Fast 3D (sua própria cópia do modelo DINOv2)
   ainda dependia deles. Corrigido com stubs/reimplementação mínima
   **no repositório clonado** (`sf3d/models/tokenizers/dinov2.py`).
2. O backend `"mmap"` padrão do `safetensors` 0.8.0 trava com um *access
   violation* do Windows ao carregar os pesos com PyTorch 2.15.0+cu132; o
   backend `"pread"` carrega o mesmo arquivo sem problema. Corrigido em
   `sf3d/system.py` (`load_model(model, weight_path, backend="pread")`).
3. Instalar o CUDA Toolkit (etapa 7, TripoSR) deixa
   `C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v<versão>` no disco;
   o `torch.utils.cpp_extension` detecta esse diretório automaticamente,
   mesmo sem `CUDA_HOME`/`CUDA_PATH` na sessão, e tentou recompilar
   `texture_baker` com CUDA usando esse Toolkit — que não tem os headers
   `crt/` reais (só stubs de depreciação), gerando outro *access violation*.
   Corrigido forçando `USE_CUDA=0` ao instalar esse pacote (passo 3 acima).
4. **O bug mais importante:** o adaptador `stable_fast_3d.py` do Espresso3D
   não fazia remoção de fundo antes de passar a imagem para o motor —
   exatamente o mesmo problema encontrado depois no TripoSR (veja a nota
   acima). Sem isso, o Stable Fast 3D falha direto com
   `ValueError: Image must be in RGBA mode`, porque seu `prepare_image()`
   exige um canal alfa como máscara de primeiro plano. Corrigido
   reproduzindo o mesmo pré-processamento do `run.py` do próprio motor
   (`remove_background` + `resize_foreground`) no adaptador do Espresso3D.

Depois dessas quatro correções, `python run.py demo_files/examples/chair1.png
--output-dir output/` (dentro da pasta clonada) gerou um `mesh.glb` real
(20 000 faces, confirmado com `trimesh`), validando o motor em si.

**Testando pela aba Image → 3D do app de verdade**, apareceu um quinto
problema — não um bug de código, mas um limite real de hardware: carregar
o modelo completo do Stable Fast 3D (DINOv2-large + CLIP ViT-B-32 + decoder +
texture baker + o próprio modelo de remoção de fundo do `rembg`) ao mesmo
tempo que o resto do que normalmente roda neste notebook (VS Code, outras
sessões de IA, navegador) chegou perto de esgotar os **16 GB de RAM** da
máquina — em um teste, a RAM livre caiu para ~750 MB e até o PowerShell
travou com `OutOfMemoryException`. Isso fez a própria remoção de fundo
(`rembg`) falhar no meio da geração, com um erro do ONNX Runtime
(`Failed to allocate memory for requested buffer`). Esse é um limite real
desta configuração de 16 GB de RAM, não um bug a esconder: feche programas
que não precisa (editores, outras sessões de IA) antes de gerar com motores
pesados como o Stable Fast 3D, e valide com memória de sobra antes de
confiar no resultado em produção.

## 8. O que implementar depois que a primeira geração funcionar

Implemente e valide em ordem, mantendo cada mudança pequena:

1. **Inicialização reproduzível:** registrar versões de Python, PyTorch, CUDA reportada pelo PyTorch, driver e dependências do motor. Documentar um comando de instalação que funcione em uma instalação limpa.
2. **Fluxo mínimo de ponta a ponta:** imagem de entrada → um motor → malha válida → redução para a contagem de polígonos → exportação GLB → preview e registro em `outputs/`.
3. **Erros recuperáveis:** tratar falta de CUDA, falta dos pesos, falha de download, imagem inválida e falta de VRAM com mensagens claras; garantir que uma falha não deixe a interface travada.
4. **Compatibilidade dos motores:** testar TripoSR primeiro. Depois testar Stable Fast 3D separadamente; os pesos exigem aceitar a licença no Hugging Face. Só tente InstantMesh depois, pois ele pede mais VRAM.
5. **Formatos adicionais:** validar GLB, OBJ, STL e 3MF antes de instalar Blender e testar FBX, USDZ ou outros formatos que dependem dele.
6. **Opcionais:** acrescentar SAM, Real-ESRGAN, Ollama e UniRig apenas quando o fluxo básico estiver estável e houver necessidade real deles.

Há pelo menos um recurso que o próprio código marca como incompleto: em `src/espresso3d/pipeline/rigging.py`, `apply_rig()` ainda não aplica nenhuma pose — nem a descrita por texto, nem a extraída de uma foto de referência, mesmo com o UniRig instalado — e termina com uma mensagem de “não implementado ainda”. O pipeline (`src/espresso3d/pipeline/__init__.py`) captura esse erro e segue sem travar a geração, exportando a malha sem rig e com um aviso. Trate pose/rig como trabalho futuro; isso não deve bloquear o primeiro GLB. O restante das opções também precisa de validação no computador, porque os testes automatizados não substituem uma execução real do motor e da GPU.

## 9. Registrar o que foi confirmado

Depois de cada etapa, anote o resultado no README ou na documentação: sistema operacional, hardware, versões usadas, comandos que funcionaram, engine testado, formato exportado e limitações observadas. Não publique chaves de API, tokens do Hugging Face, pesos de modelos ou arquivos pessoais.

Use o Git para revisar e registrar somente as mudanças feitas:

```powershell
git status
git diff
git add docs README.md
git commit -m "docs: add VS Code first-run guide"
git push -u origin test/primeira-execucao
```

Depois, abra um Pull Request no GitHub para revisar as instruções antes de incorporá-las à branch principal.

## Critério de “primeira versão funcionando”

Considere o primeiro marco concluído quando, em uma instalação nova do projeto:

- a interface abre no VS Code/Windows;
- PyTorch identifica a RTX 3060 com CUDA disponível;
- TripoSR gera uma malha a partir de uma imagem;
- a aplicação exporta um `.glb` que abre em outro visualizador;
- a geração aparece na biblioteca em `outputs/`;
- os testes existentes terminam sem falhas.

### Referências

- [README do projeto](../README.md)
- [Índice de documentação](README.md)
- [Instalação local do PyTorch](https://pytorch.org/get-started/locally/)
