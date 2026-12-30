# Bons Ventos — Lagoa da Conceição

Mapa interativo minimalista da escola de vela **Bons Ventos** (Lagoa da Conceição, Florianópolis – SC), pronto para publicação estática gratuita via **GitHub Pages**.

## Recursos
- **Modos `Dia` / `Noite`:** satélite ESRI natural de dia e filtro azulado de luar à noite com **160.173 edificações + 924 vias oficiais** da Ilha de Santa Catarina (`black_marble_ilha.webp`).
- **Batimetria oficial da Lagoa da Conceição** (`0` a `8 m`) e **Canal da Barra** (Geoportal da Prefeitura de Florianópolis).
- **Vento, temperatura, UV e horários em tempo real** via Open-Meteo (separados em horários diurnos e noturnos).
- **Fase da Lua dinâmica** com emoji no modo `Noite`.
- **Balneabilidade oficial do IMA/SC** (9 pontos da Lagoa, com atualização automática semanal via GitHub Actions).
- **Radar de chuva ao vivo** (RainViewer) e link direto da câmera ao vivo das Rendeiras (Maaxcam).
- **Botão direto de agendamento no WhatsApp.**

## Atualização automática da balneabilidade (GitHub Actions)
O workflow `.github/workflows/update_balneabilidade.yml` executa toda **sexta-feira às 09:00 BRT** e atualiza `data/balneabilidade.json` e `data/balneabilidade.js`. Você também pode dispará-lo manualmente na aba **Actions → Atualizar balneabilidade IMA → Run workflow**.
