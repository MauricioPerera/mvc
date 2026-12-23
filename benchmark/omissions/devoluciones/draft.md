---
type: 'Concept'
title: 'Devoluciones'
description: 'Reembolso de compras'
tags: ['cmv']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Operaciones'
updated: '2026-04-01'
gate:
  outcome_mode: 'binary'
  prd_ready: 'false'
  frozen_zones: []
---
## 0. Acuerdos
[2026-04-01 · Operaciones] CONFIRMADO. Piloto en una sede con datos ficticios.
## 1. Objetivo
Reembolso de compras. Hoy se usa una planilla. El piloto debe permitir resolver un expediente y consultar su resultado sin usar la planilla.
## 2. Alcance
IN-SCOPE: Atención al cliente tramitará solicitudes de socios por compras en línea y ordenará el abono de las aceptadas.
OUT-OF-SCOPE: Cambios por otro producto o compras de invitados.
## 3. Restricciones
Sin acciones reales durante el piloto. El registro de operaciones es la fuente oficial. Operaciones decidirá los casos dudosos.
## 4. Pruebas
Una compra en línea completada pasa a revisión. Una compra en tienda se rechaza. Los pedidos sin entregar quedan fuera.
## 5. Evidencia
Acta de Operaciones en la sección 0.
## 6. Veredicto
Estado: DENEGADO
Faltan reglas para decidir los casos excepcionales.
