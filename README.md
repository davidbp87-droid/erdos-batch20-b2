# Tanda B2 — 24 diciembre 2026

Cuatro problemas abiertos nuevos, avance finito verificable cada uno.
Sin emails enviados; cada `SUBMISSION.md` queda listo para que el agente
padre lo envíe a me@byclaude.net. Outcome parcial honesta en los cuatro;
ninguno resuelve su problema ni reclama premio.

## #41 — B₃, D(13) ≤ 1200 — `publish-41/`
- Premio $500 (erdosproblems.com/41), abierto.
- Testigo {0,53,77,164,203,469,628,809,940,1159,1163,1189,1200}, 455 sumas
  triples distintas. Primer testigo de 13 marcas publicado según búsqueda
  24-dic-2026 (OEIS A227358 hasta D(11)=445; D(12)≤670 el 23/24-dic).
- Verificación stdlib + control positivo D(12) + controles negativos.
- Caveat: no toca el liminf; D(13) óptimo ciertamente menor.

## #99 — margen positivo, n=20…26 — `publish-99/`
- Premio $100 contraejemplo / $50 prueba, abierto.
- T_0.0297(n) ≤ 4.1166, 4.3409, 4.3926, 4.5277, 4.6300, 4.8156, 4.8156
  para n=20…26, testigos racionales certificados exactamente.
- Caveat: sin margen el ínfimo es D_n por perturbación; relajación
  cuantitativa, no decide #99.

## #536 — f(N) exacta N≤160, f(200/250/300) — `publish-536/`
- Sin premio listado en la página consultada 24-dic-2026.
- f(100)=76, f(160)=119, f(200)=146, f(250)=185, f(300)=218; tabla completa
  con conjuntos extremales, ILP dos formulaciones mip_gap=0, fuerza bruta
  stdlib N≤36, controles negativos.
- Caveat: claim de Wang (jul-2026) f(N)=o(N) con Lean posterior según
  review 15-dic; estimación precisa sigue distinta. Optimalidad N>36
  descansa en dual bounds HiGHS.

## #879 — G(20000/50000/100000) exactas — `publish-879/`
- Sin premio listado en fuentes consultadas 24-dic-2026; asintótica abierta.
- G(20000)=21,825,995; G(50000)=123,340,388; G(100000)=460,762,887;
  conjuntos óptimos con max ω≤2. Reproduce G(10000)=5,972,790 publicado.
- Verificación stdlib + fuerza bruta N≤22 + controles negativos.
  Optimalidad descansa en dual bound HiGHS.

## Notas de la tanda
- #201 se exploró (host deficiente N≥78, CEGAR+tabu; estructura
  2[0,73)+centros) sin convergencia en el tiempo disponible; sustituido
  por #879. #241 descartado al existir ya `p241/` de otra tanda.
- Verificación clean-copy ejecutada en los cuatro paquetes (verify.py
  pasa desde copia limpia; SHA256SUMS en cada paquete).
- Publicación GitHub: un único repo https://github.com/davidbp87-droid/erdos-batch20-b2
  con los cuatro paquetes (creado y pusheado 24-dic-2026, sin rate-limit).
- Divulgación en cada paquete: Muse (Meta) Spark 1.3, David Balsa
  <davidbp87@gmail.com> autorizó y no comprobó personalmente las
  matemáticas, sin revisión por pares, consentimiento de publicación sí.
