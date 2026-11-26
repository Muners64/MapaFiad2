import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.lines as mlines
import seaborn as sns

# PU-1.1 (visitante) 2
# PU-1.2 (estudiante primeros semestres) 3
# PU-2.1 (estudiante semestres avanzados) 4
# PU-2.2 (docente) 2
# PU-3 + PU-2.1 (movilidad reducida) (estudiante avanzado) 1 

# ==============================================================================
# 0. SISTEMA DE DISEÑO CONSISTENTE CON LA INTERFAZ DE MAPA FIAD
# ==============================================================================
plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['axes.edgecolor'] = '#D5D8DC'
plt.rcParams['axes.linewidth'] = 0.8
sns.set_style("whitegrid", {'grid.color': '#EFEFEF', 'grid.linestyle': '-'})

# Paleta extraída directamente de la UI de Mapa FIAD
COLOR_OK       = '#2CA839'  # Verde principal FIAD (botón "Cómo llegar" / marcador)
COLOR_OSCURO   = '#262A30'  # Carbón oscuro FIAD (barra "¿A dónde quieres ir?")
COLOR_ALERTA   = '#E85D04'  # Naranja pin deportivo/alerta (bajo meta / fricción)
COLOR_SUAVE    = '#A8E0AE'  # Verde claro FIAD para rangos IQR
COLOR_MENTA    = '#E8F5E9'  # Fondo pestaña activa (sombreado Ruta Accesible)
COLOR_META     = '#C0392B'  # Rojo discreto para línea de referencia (Benchmark)

# Mapeo por equivalencia funcional Y orden de exposición (1.ª vez vs. 2.ª+ vez)
MAPEO_EQUIVALENCIA = {
    'T1': ['T1'],  # Ubicarte (1.ª vez) vs Ubicarte (1.ª vez)
    'T2': ['T2'],  # Íconos (1.ª vez) vs Íconos (1.ª vez)
    'T3': ['T8'],  # Estacionamiento (1.er POI) vs Cafetería (1.er POI)
    'T4': ['T5'],  # Cubículo (1.ª vez) vs Cubículo (1.ª vez)
    'T5': ['T9'],  # Biblioteca (2.º POI) vs Baño (2.º POI)
    'T6': [],      # Ruta accesible (Exclusiva sin equivalente)
    'T7': ['T9'],  # Cafetería (3.er POI) vs Baño (2.º+ POI)
    'T8': ['T9'],  # Baño (4.º POI) vs Baño (2.º+ POI)
    'T9': ['T3']   # Edificio + ruta (1.ª vez) vs Edificio + ruta (1.ª vez)
}

# ==============================================================================
# 1. DATOS DE PRUEBA (6 EN ESCALA 1-5 Y 6 EN ESCALA 1-7 CON P12)
# ==============================================================================
datos_tareas_lista = [
    # ['Participante', 'Escenario', 'Perfil', 'Tarea', 'Exito', 'Tiempo_seg', 'Errores', 'Ayudas', 'SEQ_Escala', 'SEQ_Valor']

    # visitante (1/6 escala 1-5)
    ['P01', 'Visitante', 'PU-1', 'T1', 1, 18.7, 0, 0, 5, 5],
    ['P01', 'Visitante', 'PU-1', 'T2', 1, 46.4, 1, 0, 5, 5],
    ['P01', 'Visitante', 'PU-1', 'T3', 1, 53.2, 0, 0, 5, 5],
    ['P01', 'Visitante', 'PU-1', 'T4', 1, 37.6, 0, 0, 5, 5],
    ['P01', 'Visitante', 'PU-1', 'T5', 1, 26.2, 0, 0, 5, 5],
    ['P01', 'Visitante', 'PU-1', 'T6', 1, 38.7, 0, 0, 5, 5],
    ['P01', 'Visitante', 'PU-1', 'T7', 1, 26.1, 0, 0, 5, 5],
    ['P01', 'Visitante', 'PU-1', 'T8', 1, 27.1, 0, 0, 5, 5],
    ['P01', 'Visitante', 'PU-1', 'T9', 1, 36.7, 0, 0, 5, 5],

    # visitante (2/6 escala 1-5)
    ['P02', 'Visitante', 'PU-1', 'T1', 1, 18.3, 0, 0, 5, 5],
    ['P02', 'Visitante', 'PU-1', 'T2', 1, 23.8, 0, 0, 5, 5],
    ['P02', 'Visitante', 'PU-1', 'T3', 1, 44.7, 0, 0, 5, 5],
    ['P02', 'Visitante', 'PU-1', 'T4', 1, 30.0, 0, 0, 5, 5],
    ['P02', 'Visitante', 'PU-1', 'T5', 1, 30.1, 0, 0, 5, 5],
    ['P02', 'Visitante', 'PU-1', 'T6', 1, 37.7, 0, 0, 5, 3],
    ['P02', 'Visitante', 'PU-1', 'T7', 1, 30.0, 0, 0, 5, 5],
    ['P02', 'Visitante', 'PU-1', 'T8', 1, 32.5, 0, 0, 5, 5],
    ['P02', 'Visitante', 'PU-1', 'T9', 1, 32.7, 0, 0, 5, 5],

    # estudiante (3/6 escala 1-5)
    ['P03', 'Comunidad', 'PU-2', 'T1', 1, 13.0, 0, 0, 5, 5],
    ['P03', 'Comunidad', 'PU-2', 'T2', 1, 12.2, 0, 0, 5, 5],
    ['P03', 'Comunidad', 'PU-2', 'T3', 1, 21.2, 0, 0, 5, 5],
    ['P03', 'Comunidad', 'PU-2', 'T4', 1, 18.5, 0, 0, 5, 5],
    ['P03', 'Comunidad', 'PU-2', 'T5', 1, 27.1, 0, 0, 5, 5],
    ['P03', 'Comunidad', 'PU-2', 'T6', 1, 22.5, 0, 0, 5, 4],
    ['P03', 'Comunidad', 'PU-2', 'T7', 1, 27.2, 0, 0, 5, 5],
    ['P03', 'Comunidad', 'PU-2', 'T8', 1, 15.4, 0, 0, 5, 5],
    ['P03', 'Comunidad', 'PU-2', 'T9', 1, 12.0, 0, 0, 5, 5],

    # estudiante (4/6 escala 1-5)
    ['P04', 'Comunidad', 'PU-2', 'T1', 1, 21.6, 0, 0, 5, 5],
    ['P04', 'Comunidad', 'PU-2', 'T2', 1, 24.8, 0, 0, 5, 5],
    ['P04', 'Comunidad', 'PU-2', 'T3', 1, 19.3, 0, 0, 5, 5],
    ['P04', 'Comunidad', 'PU-2', 'T4', 1, 24.6, 0, 0, 5, 5],
    ['P04', 'Comunidad', 'PU-2', 'T5', 1, 38.0, 2, 0, 5, 4],
    ['P04', 'Comunidad', 'PU-2', 'T6', 1, 12.2, 0, 0, 5, 5],
    ['P04', 'Comunidad', 'PU-2', 'T7', 1, 32.8, 1, 0, 5, 5],
    ['P04', 'Comunidad', 'PU-2', 'T8', 1, 22.2, 0, 0, 5, 5],
    ['P04', 'Comunidad', 'PU-2', 'T9', 1, 11.9, 0, 0, 5, 5],

    # estudiante (5/6 escala 1-5)
    ['P05', 'Comunidad', 'PU-2', 'T1', 1, 12.1, 0, 0, 5, 5],
    ['P05', 'Comunidad', 'PU-2', 'T2', 1, 18.0, 0, 0, 5, 5],
    ['P05', 'Comunidad', 'PU-2', 'T3', 1, 13.4, 0, 0, 5, 5],
    ['P05', 'Comunidad', 'PU-2', 'T4', 1, 19.8, 0, 0, 5, 5],
    ['P05', 'Comunidad', 'PU-2', 'T5', 1, 13.0, 0, 0, 5, 5],
    ['P05', 'Comunidad', 'PU-2', 'T6', 1, 25.2, 1, 0, 5, 5],
    ['P05', 'Comunidad', 'PU-2', 'T7', 1, 28.5, 0, 0, 5, 5],
    ['P05', 'Comunidad', 'PU-2', 'T8', 1, 18.7, 0, 0, 5, 5],
    ['P05', 'Comunidad', 'PU-2', 'T9', 1, 15.0, 0, 0, 5, 5],

    # estudiante (6/6 escala 1-5)
    ['P06', 'Comunidad', 'PU-2', 'T1', 1, 14.4, 0, 0, 5, 5],
    ['P06', 'Comunidad', 'PU-2', 'T2', 1, 53.0, 1, 0, 5, 4],
    ['P06', 'Comunidad', 'PU-2', 'T3', 1, 21.6, 0, 0, 5, 5],
    ['P06', 'Comunidad', 'PU-2', 'T4', 1, 19.3, 0, 0, 5, 5],
    ['P06', 'Comunidad', 'PU-2', 'T5', 1, 24.6, 0, 0, 5, 4],
    ['P06', 'Comunidad', 'PU-2', 'T6', 1, 25.8, 0, 0, 5, 5],
    ['P06', 'Comunidad', 'PU-2', 'T7', 1, 32.0, 0, 0, 5, 5],
    ['P06', 'Comunidad', 'PU-2', 'T8', 1, 19.2, 0, 0, 5, 4],
    ['P06', 'Comunidad', 'PU-2', 'T9', 1, 17.7, 0, 0, 5, 5],

    # docente (1/6 escala 1-7)
    ['P07', 'Comunidad', 'PU-2', 'T1', 1, 9.2, 0, 0, 7, 7],
    ['P07', 'Comunidad', 'PU-2', 'T2', 1, 19.5, 0, 0, 7, 6],
    ['P07', 'Comunidad', 'PU-2', 'T3', 1, 23.8, 2, 0, 7, 5],
    ['P07', 'Comunidad', 'PU-2', 'T4', 1, 8.8, 1, 0, 7, 7],
    ['P07', 'Comunidad', 'PU-2', 'T5', 1, 15.6, 0, 0, 7, 7],
    ['P07', 'Comunidad', 'PU-2', 'T6', 1, 14.9, 0, 0, 7, 4],
    ['P07', 'Comunidad', 'PU-2', 'T7', 1, 9.0, 0, 0, 7, 7],
    ['P07', 'Comunidad', 'PU-2', 'T8', 1, 11.2, 0, 0, 7, 6],
    ['P07', 'Comunidad', 'PU-2', 'T9', 1, 57.2, 0, 0, 7, 3],

    # docente (2/6 escala 1-7)
    ['P08', 'Comunidad', 'PU-2', 'T1', 1, 14.2, 0, 0, 7, 7],
    ['P08', 'Comunidad', 'PU-2', 'T2', 1, 20.3, 0, 0, 7, 7],
    ['P08', 'Comunidad', 'PU-2', 'T3', 1, 17.6, 0, 0, 7, 7],
    ['P08', 'Comunidad', 'PU-2', 'T4', 1, 18.6, 0, 0, 7, 7],
    ['P08', 'Comunidad', 'PU-2', 'T5', 1, 16.7, 0, 0, 7, 7],
    ['P08', 'Comunidad', 'PU-2', 'T6', 1, 15.1, 0, 0, 7, 7],
    ['P08', 'Comunidad', 'PU-2', 'T7', 1, 21.6, 0, 0, 7, 7],
    ['P08', 'Comunidad', 'PU-2', 'T8', 1, 21.2, 0, 0, 7, 7],
    ['P08', 'Comunidad', 'PU-2', 'T9', 1, 7.4, 0, 0, 7, 7],

    # estudiante (3/6 escala 1-7)
    ['P09', 'Comunidad', 'PU-1', 'T1', 1, 16.8, 0, 1, 7, 7],
    ['P09', 'Comunidad', 'PU-1', 'T2', 1, 18.8, 0, 0, 7, 7],
    ['P09', 'Comunidad', 'PU-1', 'T3', 1, 8.8, 0, 0, 7, 7],
    ['P09', 'Comunidad', 'PU-1', 'T4', 1, 5.8, 0, 0, 7, 7],
    ['P09', 'Comunidad', 'PU-1', 'T5', 1, 36.4, 2, 0, 7, 6],
    ['P09', 'Comunidad', 'PU-1', 'T6', 1, 16.1, 0, 0, 7, 7],
    ['P09', 'Comunidad', 'PU-1', 'T7', 1, 17.9, 0, 0, 7, 6],
    ['P09', 'Comunidad', 'PU-1', 'T8', 1, 8.2, 0, 0, 7, 7],
    ['P09', 'Comunidad', 'PU-1', 'T9', 1, 2.5, 0, 0, 7, 7],

    # estudiante (4/6 escala 1-7)
    ['P10', 'Comunidad', 'PU-1', 'T1', 1, 11.5, 0, 0, 7, 7],
    ['P10', 'Comunidad', 'PU-1', 'T2', 1, 23.6, 0, 0, 7, 6],
    ['P10', 'Comunidad', 'PU-1', 'T3', 1, 15.3, 0, 0, 7, 7],
    ['P10', 'Comunidad', 'PU-1', 'T4', 1, 6.8, 0, 0, 7, 7],
    ['P10', 'Comunidad', 'PU-1', 'T5', 1, 24.3, 0, 0, 7, 5],
    ['P10', 'Comunidad', 'PU-1', 'T6', 1, 9.0, 0, 0, 7, 7],
    ['P10', 'Comunidad', 'PU-1', 'T7', 1, 17.1, 0, 0, 7, 6],
    ['P10', 'Comunidad', 'PU-1', 'T8', 1, 8.8, 0, 0, 7, 7],
    ['P10', 'Comunidad', 'PU-1', 'T9', 1, 7.6, 0, 0, 7, 7],

    # estudiante (5/6 escala 1-7)
    ['P11', 'Comunidad', 'PU-1', 'T1', 1, 4.1, 0, 0, 7, 7],
    ['P11', 'Comunidad', 'PU-1', 'T2', 1, 14.6, 0, 0, 7, 7],
    ['P11', 'Comunidad', 'PU-1', 'T3', 1, 8.6, 0, 0, 7, 7],
    ['P11', 'Comunidad', 'PU-1', 'T4', 1, 7.4, 0, 0, 7, 7],
    ['P11', 'Comunidad', 'PU-1', 'T5', 1, 26.2, 0, 0, 7, 6],
    ['P11', 'Comunidad', 'PU-1', 'T6', 1, 9.2, 0, 0, 7, 7],
    ['P11', 'Comunidad', 'PU-1', 'T7', 1, 25.6, 0, 0, 7, 7],
    ['P11', 'Comunidad', 'PU-1', 'T8', 1, 8.4, 0, 0, 7, 7],
    ['P11', 'Comunidad', 'PU-1', 'T9', 1, 4.0, 0, 0, 7, 7],

    # P12 (PU-3 - 6/6 Escala SEQ 1-7)
    #['P12', 'Comunidad', 'PU-3', 'T1', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Comunidad', 'PU-3', 'T2', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Accesibilidad_Extra', 'PU-3', 'T2.5', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Comunidad', 'PU-3', 'T3', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Comunidad', 'PU-3', 'T4', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Comunidad', 'PU-3', 'T5', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Comunidad', 'PU-3', 'T6', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Comunidad', 'PU-3', 'T7', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Comunidad', 'PU-3', 'T8', 0, 0.0, 0, 0, 7, 0],
    #['P12', 'Comunidad', 'PU-3', 'T9', 0, 0.0, 0, 0, 7, 0],
]

df_all = pd.DataFrame(datos_tareas_lista, columns=[
    'Participante', 'Escenario', 'Perfil', 'Tarea', 'Exito', 'Tiempo_seg', 'Errores', 'Ayudas', 'SEQ_Escala', 'SEQ_Valor'
])

df_tareas = df_all[df_all['Escenario'] == 'Comunidad'].copy()
df_visitante = df_all[df_all['Escenario'] == 'Visitante'].copy()
df_extra_p12 = df_all[df_all['Escenario'] == 'Accesibilidad_Extra'].copy()

datos_sus_lista = [
    ['P01', 'PU-1', 5, 1, 5, 1, 5, 1, 1, 5, 1],
    ['P02', 'PU-1', 5, 1, 4, 1, 5, 1, 1, 5, 1],
    ['P03', 'PU-2', 4, 1, 2, 2, 5, 1, 1, 5, 1],
    ['P04', 'PU-2', 5, 1, 5, 1, 5, 3, 5, 5, 1],
    ['P05', 'PU-2', 5, 3, 5, 4, 4, 1, 2, 5, 3],
    ['P06', 'PU-2', 5, 4, 5, 2, 4, 1, 1, 5, 1],
    ['P07', 'PU-2', 5, 1, 5, 1, 5, 1, 1, 5, 1],
    ['P08', 'PU-2', 5, 2, 1, 1, 5, 1, 1, 5, 1],
    ['P09', 'PU-1', 5, 2, 5, 1, 5, 1, 1, 5, 1],
    ['P10', 'PU-1', 5, 3, 4, 5, 5, 1, 3, 5, 1],
    ['P11', 'PU-1', 5, 1, 4, 1, 5, 1, 1, 5, 1],
    # ['P12', 'PU-3', 0, 0, 0, 0, 0, 0, 0, 0, 0],
]

df_sus = pd.DataFrame(datos_sus_lista, columns=[
    'Participante', 'Perfil', 'Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q8', 'Q9', 'Q10'
])

orden_tareas = [f'T{i}' for i in range(1, 10)]
bbox_etiqueta = dict(boxstyle='round,pad=0.18', facecolor='white', edgecolor='none', alpha=0.88)
n_comunidad = df_tareas['Participante'].nunique()
n_visitantes = df_visitante['Participante'].nunique()

# ==============================================================================
# GRÁFICA 1: DURACIÓN POR TAREA — COMUNIDAD INTERNA SOLA (n=9)
# ==============================================================================
fig, ax = plt.subplots(figsize=(10, 5.5))

stats_tiempo = df_tareas.groupby('Tarea')['Tiempo_seg'].agg(
    mediana='median',
    q1=lambda x: x.quantile(0.25),
    q3=lambda x: x.quantile(0.75)
).reindex(orden_tareas)

for i, t in enumerate(orden_tareas):
    q1 = stats_tiempo.loc[t, 'q1']
    q3 = stats_tiempo.loc[t, 'q3']
    med = stats_tiempo.loc[t, 'mediana']
    
    ax.plot([i, i], [q1, q3], color=COLOR_SUAVE, linewidth=14, alpha=0.75, solid_capstyle='butt', zorder=2)
    ax.hlines(med, i - 0.24, i + 0.24, color=COLOR_OSCURO, linewidth=2.5, zorder=4)
    # Etiqueta pegada justo arriba del IQR (q3) para no alejarse por datos atípicos
    ax.text(i, q3 + 1.8, f'{med:.1f}s', ha='center', va='bottom',
            color=COLOR_OSCURO, fontweight='bold', fontsize=9.5, bbox=bbox_etiqueta, zorder=5)

np.random.seed(10)
for i, t in enumerate(orden_tareas):
    sub = df_tareas[df_tareas['Tarea'] == t]
    jitter = np.random.uniform(-0.10, 0.10, size=len(sub))
    ax.scatter(np.repeat(i, len(sub)) + jitter, sub['Tiempo_seg'],
               color=COLOR_OK, s=55, alpha=0.92, edgecolors='white', linewidth=0.8, zorder=3)

ax.set_ylim(0, max(df_tareas['Tiempo_seg'].max() * 1.12, 10))
ax.set_xticks(range(len(orden_tareas)))
ax.set_xticklabels(orden_tareas, rotation=0, ha='center', fontsize=10, fontweight='bold', color=COLOR_OSCURO)
ax.set_title(f'Tiempo por Tarea — Comunidad Interna (n={n_comunidad})', fontsize=13.5, fontweight='bold', pad=28, color=COLOR_OSCURO)
ax.set_ylabel('Segundos', fontsize=11, fontweight='bold', color=COLOR_OSCURO)

leyenda_g1 = [
    mlines.Line2D([], [], color=COLOR_OSCURO, linewidth=2.5, label='Mediana'),
    mpatches.Patch(color=COLOR_SUAVE, label='50% central (IQR)'),
    mlines.Line2D([], [], color='white', marker='o', markerfacecolor=COLOR_OK, markersize=8, label='Participante')
]
ax.legend(handles=leyenda_g1, loc='upper center', bbox_to_anchor=(0.5, 1.09), ncol=3, frameon=False, fontsize=9.5)

sns.despine(left=True)
ax.xaxis.grid(False)
plt.tight_layout()
plt.savefig('1_Tiempo_Comunidad.png', dpi=300)
plt.close()

# ==============================================================================
# GRÁFICA 2: DISPERSIÓN VISITANTES (n=2) VS COMUNIDAD POR ORDEN DE EXPOSICIÓN
# ==============================================================================
fig, ax = plt.subplots(figsize=(10.5, 5.6))
x = np.arange(len(orden_tareas))

np.random.seed(42)
for idx, t_vis in enumerate(orden_tareas):
    # 1. Puntos verdes de referencia (Comunidad Interna en tarea equivalente por orden)
    tareas_equiv = MAPEO_EQUIVALENCIA[t_vis]
    if tareas_equiv:
        sub_com = df_tareas[df_tareas['Tarea'].isin(tareas_equiv)]['Tiempo_seg']
        jitter_com = np.random.uniform(-0.14, 0.14, size=len(sub_com))
        ax.scatter(np.repeat(idx, len(sub_com)) + jitter_com, sub_com,
                   color=COLOR_OK, s=55, alpha=0.88, edgecolors='white', linewidth=0.8, zorder=3)

    # 2. Puntos naranjas de Visitantes (n=2) con texto más grande en NEGRO
    sub_vis = df_visitante[df_visitante['Tarea'] == t_vis].sort_values('Tiempo_seg')
    vals = sub_vis['Tiempo_seg'].tolist()
    offsets_vis = [-0.15, 0.15] if len(vals) == 2 else [0.0]
    y_lifts = [1.5, 4.2] if (len(vals) == 2 and abs(vals[1] - vals[0]) < 2.5) else [1.5, 1.5]

    for offset, y_lift, val_t in zip(offsets_vis, y_lifts, vals):
        ax.scatter(idx + offset, val_t, color=COLOR_ALERTA, s=90,
                   edgecolors='white', linewidth=1.0, zorder=4)
        ax.text(idx + offset, val_t + y_lift, f'{val_t:.1f}s', ha='center', va='bottom',
                fontsize=9.5, fontweight='bold', color='#000000', bbox=bbox_etiqueta, zorder=5)

max_y_g2 = max(df_visitante['Tiempo_seg'].max(), df_tareas['Tiempo_seg'].max()) * 1.15
ax.set_ylim(0, max_y_g2)
ax.set_xticks(x)
ax.set_xticklabels(orden_tareas, rotation=0, ha='center', fontsize=10, fontweight='bold', color=COLOR_OSCURO)
ax.set_title(f'Tiempo Visitantes (n={n_visitantes}) vs. Comunidad por Equivalencia de Exposición (n={n_comunidad})',
             fontsize=12.5, fontweight='bold', pad=28, color=COLOR_OSCURO)
ax.set_ylabel('Segundos', fontsize=11, fontweight='bold', color=COLOR_OSCURO)

leyenda_g2 = [
    mlines.Line2D([], [], color='white', marker='o', markerfacecolor=COLOR_ALERTA, markersize=9.5, label=f'Visitantes (n={n_visitantes})'),
    mlines.Line2D([], [], color='white', marker='o', markerfacecolor=COLOR_OK, markersize=8, label=f'Comunidad Interna (n={n_comunidad})')
]
ax.legend(handles=leyenda_g2, loc='upper center', bbox_to_anchor=(0.5, 1.09), ncol=2, frameon=False, fontsize=9.5)

sns.despine(left=True)
ax.xaxis.grid(False)
plt.tight_layout()
plt.savefig('2_Tiempo_Visitante_vs_Comunidad.png', dpi=300)
plt.close()

# ==============================================================================
# GRÁFICA 3: SEQ COMBINADO LIMPIO (SOLO T1-T9 Y NÚMEROS EN NEGRO)
# ==============================================================================
df_seq5_com = df_tareas[(df_tareas['SEQ_Escala'] == 5) & (df_tareas['SEQ_Valor'] > 0)]
df_seq7_com = df_tareas[(df_tareas['SEQ_Escala'] == 7) & (df_tareas['SEQ_Valor'] > 0)]

stats_5 = df_seq5_com.groupby('Tarea')['SEQ_Valor'].mean().reindex(orden_tareas).fillna(0)
stats_7 = df_seq7_com.groupby('Tarea')['SEQ_Valor'].mean().reindex(orden_tareas).fillna(0)

fig, ax = plt.subplots(figsize=(10.5, 5.5))
x_seq = np.arange(len(orden_tareas))
w_seq = 0.32
sep = 0.03

bars_7 = ax.bar(x_seq - w_seq/2 - sep, stats_7, width=w_seq, color=COLOR_OSCURO, zorder=3)
bars_5 = ax.bar(x_seq + w_seq/2 + sep, stats_5, width=w_seq, color=COLOR_OK, zorder=3)

ax.axhline(7.0, color=COLOR_OSCURO, linestyle='--', linewidth=1.6, zorder=4)
ax.axhline(5.0, color=COLOR_OK, linestyle='--', linewidth=1.6, zorder=4)

for bar, val in zip(bars_7, stats_7):
    if val > 0:
        ax.text(bar.get_x() + bar.get_width()/2, val + 0.12, f'{val:.2f}',
                ha='center', va='bottom', color=COLOR_OSCURO, fontweight='bold', fontsize=8.5,
                bbox=bbox_etiqueta, zorder=5)

for bar, val in zip(bars_5, stats_5):
    if val > 0:
        ax.text(bar.get_x() + bar.get_width()/2, val + 0.12, f'{val:.2f}',
                ha='center', va='bottom', color=COLOR_OSCURO, fontweight='bold', fontsize=8.5,
                bbox=bbox_etiqueta, zorder=5)

ax.set_ylim(1, 7.65)
ax.set_yticks(range(1, 8))
ax.set_xticks(x_seq)
ax.set_xticklabels(orden_tareas, rotation=0, ha='center', fontsize=10, fontweight='bold', color=COLOR_OSCURO)
ax.set_title('Facilidad Percibida SEQ', fontsize=13, fontweight='bold', pad=28, color=COLOR_OSCURO)
ax.set_ylabel('Puntaje SEQ', fontsize=11, fontweight='bold', color=COLOR_OSCURO)

leyenda_seq_dual = [
    mpatches.Patch(color=COLOR_OSCURO, label='Escala 1–7'),
    mlines.Line2D([], [], color=COLOR_OSCURO, linestyle='--', linewidth=1.6, label='Tope escala 7'),
    mpatches.Patch(color=COLOR_OK, label='Escala 1–5'),
    mlines.Line2D([], [], color=COLOR_OK, linestyle='--', linewidth=1.6, label='Tope escala 5')
]
ax.legend(handles=leyenda_seq_dual, loc='upper center', bbox_to_anchor=(0.5, 1.09), ncol=4, frameon=False, fontsize=9)

sns.despine(left=True)
ax.xaxis.grid(False)
plt.tight_layout()
plt.savefig('3_SEQ_Unificado_Comunidad.png', dpi=300)
plt.close()

# ==============================================================================
# GRÁFICA 4: PUNTAJE SUS GLOBAL (N=11 hoy / N=12 con P12)
# ==============================================================================
positivos_9 = [df_sus[f'Q{i}'] - 1 for i in [1, 3, 5, 9]]
negativos_9 = [5 - df_sus[f'Q{i}'] for i in [2, 4, 6, 8, 10]]
df_sus['SUS_Score'] = ((sum(positivos_9) + sum(negativos_9)) / 36.0) * 100
promedio_sus = df_sus['SUS_Score'].mean()
n_sus = len(df_sus)

fig, ax = plt.subplots(figsize=(10, 5.5))
bars = ax.bar(range(n_sus), df_sus['SUS_Score'], color=COLOR_OK, width=0.55, zorder=3)

ax.set_ylim(0, 112)
ax.set_yticks(range(0, 101, 20))
ax.axhline(68, color=COLOR_META, linestyle='--', linewidth=1.5, zorder=4)
ax.axhline(promedio_sus, color=COLOR_OSCURO, linestyle='-', linewidth=2.0, zorder=4)

ax.set_title('SUS', fontsize=13.5, fontweight='bold', pad=28, color=COLOR_OSCURO)
ax.set_ylabel('Puntaje (0–100)', fontsize=11, fontweight='bold', color=COLOR_OSCURO)
ax.set_xticks(range(n_sus))
ax.set_xticklabels([f"{p}\n({perf})" for p, perf in zip(df_sus['Participante'], df_sus['Perfil'])], fontsize=9.5)

for bar in bars:
    yval = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, yval + 2.0, f'{yval:.1f}',
            ha='center', va='bottom', fontweight='bold', fontsize=9.5, color=COLOR_OSCURO, bbox=bbox_etiqueta, zorder=5)

leyenda_g4 = [
    mpatches.Patch(color=COLOR_OK, label='Puntaje SUS'),
    mlines.Line2D([], [], color=COLOR_META, linestyle='--', linewidth=1.5, label='Estándar (68.0)'),
    mlines.Line2D([], [], color=COLOR_OSCURO, linestyle='-', linewidth=2.0, label=f'Promedio ({promedio_sus:.1f})')
]
ax.legend(handles=leyenda_g4, loc='upper center', bbox_to_anchor=(0.5, 1.09), ncol=3, frameon=False, fontsize=9)

sns.despine(left=True)
ax.xaxis.grid(False)
plt.tight_layout()
plt.savefig('4_SUS_Global.png', dpi=300)
plt.close()

# ==============================================================================
# TABLA VISUAL 1: SEQ VISITANTES (MINIMALISTA: TAREA, P01, P02)
# ==============================================================================
tabla_seq_vis = df_visitante.pivot(index='Tarea', columns='Participante', values='SEQ_Valor').reindex(orden_tareas)
filas_t1 = []
for t in orden_tareas:
    p1_val = int(tabla_seq_vis.loc[t, 'P01'])
    p2_val = int(tabla_seq_vis.loc[t, 'P02'])
    filas_t1.append([t, str(p1_val), str(p2_val)])

fig, ax = plt.subplots(figsize=(5.0, 4.0))
ax.axis('off')
ax.set_title('SEQ 1-5 Visitantes',
             fontsize=12.5, fontweight='bold', color=COLOR_OSCURO, pad=12)

cols_t1 = ['Tarea', 'P01', 'P02']
col_widths_t1 = [0.34, 0.33, 0.33]

tbl1 = ax.table(cellText=filas_t1, colLabels=cols_t1, colWidths=col_widths_t1,
                loc='center', cellLoc='center')
tbl1.auto_set_font_size(False)
tbl1.set_fontsize(10)
tbl1.scale(1, 1.65)

for (row, col), cell in tbl1.get_celld().items():
    cell.set_edgecolor('#D5D8DC')
    cell.set_linewidth(0.8)
    if row == 0:
        cell.set_facecolor(COLOR_OSCURO)
        cell.get_text().set_color('white')
        cell.get_text().set_weight('bold')
    else:
        if row == 6:  # T6 (Ruta accesible)
            cell.set_facecolor(COLOR_MENTA)
            if col == 2:
                cell.get_text().set_color(COLOR_ALERTA)
                cell.get_text().set_weight('bold')
        else:
            cell.set_facecolor('white' if row % 2 == 1 else '#F8F9F9')
        if col == 0:
            cell.get_text().set_weight('bold')

plt.tight_layout()
plt.savefig('5_Tabla_SEQ_Visitantes.png', dpi=300, bbox_inches='tight')
plt.close()

# ==============================================================================
# GRÁFICA 5: INCIDENCIAS CONSOLIDADAS T1–T9 (TODOS LOS DATOS)
# ==============================================================================
df_base_t1_t9 = df_all[df_all['Tarea'].isin(orden_tareas)]
inc_por_tarea = df_base_t1_t9.groupby('Tarea')[['Errores', 'Ayudas']].sum().reindex(orden_tareas).fillna(0)

fig, ax = plt.subplots(figsize=(10, 5.2))
x_inc = np.arange(len(orden_tareas))
w_inc = 0.48

b_err = ax.bar(x_inc, inc_por_tarea['Errores'], width=w_inc, color=COLOR_ALERTA, label='Errores', zorder=3)
b_ayu = ax.bar(x_inc, inc_por_tarea['Ayudas'], bottom=inc_por_tarea['Errores'],
               width=w_inc, color=COLOR_OSCURO, label='Ayudas', zorder=3)

totales_inc = inc_por_tarea['Errores'] + inc_por_tarea['Ayudas']
for idx, (err, ayu, tot) in enumerate(zip(inc_por_tarea['Errores'], inc_por_tarea['Ayudas'], totales_inc)):
    if tot > 0:
        ax.text(idx, tot + 0.12, f'{int(tot)}', ha='center', va='bottom',
                fontweight='bold', fontsize=9.5, color=COLOR_OSCURO, bbox=bbox_etiqueta, zorder=5)
    else:
        ax.text(idx, 0.12, '0', ha='center', va='bottom',
                fontsize=8.5, color='#95A5A6', zorder=5)

max_y_inc = max(totales_inc.max() + 1.2, 5)
ax.set_ylim(0, max_y_inc)
ax.set_yticks(range(0, int(max_y_inc) + 1))
ax.set_xticks(x_inc)
ax.set_xticklabels(orden_tareas, rotation=0, ha='center', fontsize=10, fontweight='bold', color=COLOR_OSCURO)
ax.set_title(f'Errores y ayudas por tarea', fontsize=13.5, fontweight='bold', pad=28, color=COLOR_OSCURO)
ax.set_ylabel('Cantidad', fontsize=11, fontweight='bold', color=COLOR_OSCURO)

leyenda_g5 = [
    mpatches.Patch(color=COLOR_ALERTA, label=f"Errores ({int(inc_por_tarea['Errores'].sum())})"),
    mpatches.Patch(color=COLOR_OSCURO, label=f"Ayudas ({int(inc_por_tarea['Ayudas'].sum())})")
]
ax.legend(handles=leyenda_g5, loc='upper center', bbox_to_anchor=(0.5, 1.09), ncol=2, frameon=False, fontsize=9.5)

sns.despine(left=True)
ax.xaxis.grid(False)
plt.tight_layout()
plt.savefig('6_Fricciones_T1_a_T9.png', dpi=300)
plt.close()

print(f"Promedio SUS Global (N={n_sus}): {promedio_sus:.2f} / 100")
print("¡Las 5 gráficas y la tabla visual de SEQ Visitantes se generaron correctamente!")