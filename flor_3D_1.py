import bpy
import numpy as np
from mathutils import Vector

#Parámetros
num_x = 30
num_t = 360  
t_max = 20 * np.pi + 4 * np.pi

#Generar malla paramétrica 
verts = []
faces = []

# Precalcular valores
x_vals = np.linspace(0, 1, num_x)
t_vals = np.linspace(0, 1, num_t) * t_max

for i, t in enumerate(t_vals):
    p = 0.5 * np.pi * np.exp(-t / (8 * np.pi))
    change = np.sin(15 * t) / 150
    u = 1 - (1 - (3.3 * t % (2 * np.pi)) / np.pi)**4 / 2 + change
    for j, x in enumerate(x_vals):
        y = 2 * (x**2 - x)**2 * np.sin(p)
        r = u * (x * np.sin(p) + y * np.cos(p)) * 1.5
        h = u * (x * np.cos(p) - y * np.sin(p))
        X = r * np.cos(t)
        Y = r * np.sin(t)
        Z = h
        verts.append((X, Y, Z))

# Crear caras 
for i in range(num_t - 1):
    for j in range(num_x - 1):
        v0 = i * num_x + j
        v1 = i * num_x + (j + 1)
        v2 = (i + 1) * num_x + (j + 1)
        v3 = (i + 1) * num_x + j
        faces.append((v0, v1, v2, v3))

#Crear objeto en Blender
mesh = bpy.data.meshes.new("Flor")
mesh.from_pydata(verts, [], faces)
mesh.update()

obj = bpy.data.objects.new("Flor", mesh)
bpy.context.collection.objects.link(obj)

#Configuración de escena: fondo negro
bpy.context.scene.render.engine = 'BLENDER_EEVEE'
bpy.context.scene.world.use_nodes = True
bg = bpy.context.scene.world.node_tree.nodes['Background']
bg.inputs[0].default_value = (0, 0, 0, 1)  # Fondo negro
bg.inputs[1].default_value = 0.0

#centrar vista y suavizar sombras 
bpy.ops.object.select_all(action='DESELECT')
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
bpy.ops.view3d.view_selected()
bpy.ops.object.shade_smooth()