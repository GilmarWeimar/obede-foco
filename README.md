# Obede Foco

Aplicativo de estudo que contabiliza períodos de presença e ausência diante da webcam. Oferece um modo livre e ciclos Pomodoro, com histórico, gráficos e armazenamento local. O processamento da câmera acontece no próprio computador.

> **Presença não é concentração.** O Obede Foco identifica se há um rosto na câmera para separar tempo de estudo e pausa. Ele não avalia atenção, aprendizado ou produtividade.

## Funcionalidades

- **Modo livre:** inicia o monitoramento e registra estudo e pausas até a sessão ser finalizada.
- **Pomodoro:** blocos de 25, 40 ou 50 minutos, além de uma opção de 1 minuto para testes. A meta de estudo e as pausas podem ser ajustadas. O cronômetro alterna as etapas, enquanto a câmera registra o tempo efetivo de presença e ausência.
- **Histórico e gráficos:** consulta por dia e por período, identificação do modo, exclusão de registros e comparação de estudo e pausa.
- **Exportação:** resumo em CSV e dados do histórico em JSON.
- **Visual reativo:** verde durante o estudo e laranja durante a pausa detectada.
- **Dados de exemplo:** podem ser carregados pela tela Histórico para experimentar os gráficos.

## Requisitos

- Python 3 instalado e disponível como `python` no terminal.
- Navegador moderno com acesso à webcam e suporte a WebAssembly.
- Windows para o atalho `.cmd`. Em outros sistemas, use o comando manual abaixo.

Não é necessário instalar pacotes Python, criar conta, usar uma API externa ou adicionar uma extensão ao navegador. O detector facial, o modelo e os arquivos WebAssembly necessários estão em `dist/vendor/`.

## Como executar

1. Clone o repositório e entre na pasta:

   ```powershell
   git clone https://github.com/GilmarWeimar/obede-foco.git
   cd obede-foco
   ```

2. No Windows, abra `Iniciar Obede Foco.cmd`. Pelo terminal, em qualquer sistema com Python 3, execute:

   ```powershell
   python workeye_local.py
   ```

3. O navegador abrirá `http://127.0.0.1:4173/`. Autorize a câmera quando solicitado e inicie uma sessão.

Para encerrar o servidor, pressione `Ctrl+C` no terminal ou feche a janela do atalho. Se a porta 4173 estiver ocupada, escolha outra antes de iniciar, por exemplo, no PowerShell:

```powershell
$env:OBEDE_PORT = '4174'
python workeye_local.py
```

## Privacidade e armazenamento

- O servidor escuta apenas em `127.0.0.1`, no computador em que foi iniciado.
- Os quadros da webcam são analisados no navegador. O aplicativo não grava vídeo, não salva imagens e não usa o microfone.
- O histórico fica no armazenamento local do navegador e em `data/history.json`, criado e atualizado no mesmo computador pelo servidor local.
- A página usa uma política de segurança que restringe conexões externas. Os recursos de detecção são carregados da pasta local `dist/vendor/`.
- `data/history.json` está no `.gitignore` para evitar que registros pessoais sejam enviados ao GitHub. Um clone novo começa sem esse arquivo; o aplicativo o cria quando necessário.
- Ao escolher exportar CSV ou JSON, o arquivo é baixado pelo navegador para o dispositivo do usuário.

Consulte [PRIVACIDADE.md](PRIVACIDADE.md) para um resumo específico do tratamento de dados. Se você decidir hospedar uma versão na internet, revise a arquitetura e a política de privacidade antes de afirmar que todos os dados permanecem apenas no seu computador.

## Estrutura do projeto

| Caminho | Finalidade |
| --- | --- |
| `dist/index.html` | Interface e lógica do aplicativo |
| `dist/vendor/` | Detector, modelo facial e arquivos WebAssembly executados localmente |
| `workeye_local.py` | Servidor HTTP local e persistência do histórico em JSON |
| `Iniciar Obede Foco.cmd` | Atalho de inicialização no Windows |
| `data/history.json` | Histórico pessoal criado durante o uso; ignorado pelo Git |

## Componentes de terceiros

A detecção facial utiliza arquivos do [MediaPipe Tasks Vision](https://github.com/google-ai-edge/mediapipe), distribuído sob a licença Apache 2.0. Uma cópia da licença acompanha o projeto em [third_party/MEDIAPIPE-LICENSE](third_party/MEDIAPIPE-LICENSE). O modelo e o runtime são fornecidos junto com o aplicativo para permitir seu uso local.

O código próprio deste repositório ainda não possui uma licença de uso definida. Isso não altera as licenças dos componentes de terceiros.
