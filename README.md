# ZEU$

Terminal customizado com câmera remota, controle de Android, banco de
mentirinha, presença/chamada de voz entre terminais, compilação de
placas (Arduino/ESP32/ESP8266) e uma API pra tudo isso.

Desenvolvido por Arthur Ventrameli Furlan.

## Primeiro uso

```
python instalar.py
```

Isso confere/instala as bibliotecas usadas pelos projetos e gera o
token da ZEU$ API.

## Arquivos

| Arquivo | O que é |
|---|---|
| `zeu.py` | O terminal ZEU$ em si — roda `python zeu.py` |
| `zeu_api.py` | API HTTP que expõe os comandos do ZEU$ (`/executar`, `/chat`) |
| `zeu_api_config.json` | Token da API (gerado automaticamente) |
| `banco_db.py` | Banco de dados do ZEU$ BANK (saldo, Pix, chat de suporte) |
| `banco_server.py` | Site do ZEU$ BANK (simulação, sem dinheiro real) |
| `banco.html` | Interface web do ZEU$ BANK |
| `zeu_live_server.py` | Servidor de presença/sinalização do ZEU$ AO-VIVO |
| `zeu_live_config.json` | Endereço do servidor do ZEU$ AO-VIVO |
| `camera.html` / `server.py` | ZEU$ CAM LINK (câmera do celular por WebRTC) |
| `zeu_cam_config.json` | Configuração do CAM LINK |

## Como rodar cada parte

- **Terminal:** `python zeu.py`
- **ZEU$ BANK:** `python banco_server.py`, depois abra `http://127.0.0.1:8900`
- **ZEU$ AO-VIVO:** `python zeu_live_server.py` num servidor acessível
  pelos dois lados (local, VPS ou túnel do Cloudflare); depois `/ao-vivo`
  no terminal de cada um
- **ZEU$ API:** `python zeu_api.py`, use o token mostrado na tela (ou
  gerado pelo `instalar.py`) no header `Authorization: Bearer <token>`
- **ZEU$ CAM LINK:** `python server.py`, abra `camera.html` no celular

## Dependências

`aiohttp`, `aiortc`, `opencv-python`, `sounddevice`, `numpy` — o
`instalar.py` já cuida disso.

## Aviso de segurança

A ZEU$ API e o `/placa`/comandos de sistema do terminal dão acesso
total à máquina onde rodam, sem pedir permissão de administrador.
**Nunca** exponha essas portas na internet sem o token e sem entender
o risco — qualquer um que tiver o link e o token controla essa
máquina.
