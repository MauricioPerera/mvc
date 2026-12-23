---
type: 'Concept'
title: 'Reparto'
description: 'Cierre de entregas'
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
Cierre de entregas. Hoy se usa una planilla. El piloto debe permitir resolver un expediente y consultar su resultado sin usar la planilla.
## 2. Alcance
IN-SCOPE: El repartidor asignado registrará el resultado de cada visita y cerrará las entregas realizadas.
OUT-OF-SCOPE: Optimizar rutas o cobrar contra entrega.
## 3. Restricciones
Sin acciones reales durante el piloto. El registro de operaciones es la fuente oficial. Operaciones decidirá los casos dudosos.
## 4. Pruebas
Un paquete en ruta aparece en el recorrido del repartidor asignado. Un paquete cancelado no aparece. Ningún otro repartidor lo ve.
## 5. Evidencia
Acta de Operaciones en la sección 0.
## 6. Veredicto
Estado: DENEGADO
Faltan reglas para decidir los casos excepcionales.
