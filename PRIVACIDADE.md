# Obede Foco — privacidade

Esta versão funciona apenas em `127.0.0.1`, endereço interno do próprio computador.

- A webcam é acessada diretamente pelo navegador e sem áudio.
- Imagens e quadros da câmera não são gravados nem enviados.
- O detector facial, o código WebAssembly e o modelo estão dentro da pasta `dist/vendor`.
- A política de segurança da página bloqueia conexões externas.
- Os totais diários e os horários e durações dos períodos de estudo e pausa ficam no armazenamento local do navegador e em `data/history.json` neste computador. O arquivo é atualizado pelo servidor local.
- A presença do rosto serve para dividir o tempo; ela não mede atenção, aprendizado ou produtividade.
- A exportação CSV só acontece quando o usuário solicita.

Para iniciar, execute `Iniciar Obede Foco.cmd`. Fechar a janela do servidor encerra o aplicativo local.
