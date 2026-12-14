import sand3d as s3d

WIDTH = 3.81
LENGTH = 152.4
HEIGHT = 3.81
CHAMFER_WIDTH = 3.81

section = s3d.poly([(-LENGTH / 2, 0), (LENGTH / 2, 0), (LENGTH / 2 - CHAMFER_WIDTH, HEIGHT), (-LENGTH / 2 + CHAMFER_WIDTH, HEIGHT)])
frame = s3d.Frame(normal=(1, 0, 0), up=(0, 0, 1))
part = s3d.extrude("ChamferedExtrusion", section, WIDTH, on=frame)