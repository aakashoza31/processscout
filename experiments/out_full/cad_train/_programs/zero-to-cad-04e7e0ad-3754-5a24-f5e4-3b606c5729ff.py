import sand3d as s3d
import math
MODULE = 2.0
TEETH = 28
PRESSURE_ANGLE_DEG = 20.0
GEAR_THICKNESS = 12.0
HUB_DIAMETER = 30.0
HUB_DEPTH = 6.0
BORE_DIAMETER = 8.0
CHAMFER_DIST = 0.5
pitch_diameter = MODULE * TEETH
pitch_radius = pitch_diameter / 2
addendum = MODULE
dedendum = 1.25 * MODULE
outer_radius = pitch_radius + addendum
root_radius = pitch_radius - dedendum
hub_radius = HUB_DIAMETER / 2
circular_pitch = math.pi * MODULE
tooth_thickness = circular_pitch / 2
slot_width = circular_pitch - tooth_thickness
slot_depth = outer_radius - root_radius
rib_width = GEAR_THICKNESS / 4
rib_center = root_radius + slot_depth / 2
gear = s3d.cylinder("gear", outer_radius * 2, GEAR_THICKNESS)
s3d.hole(gear, BORE_DIAMETER)
cavity = s3d.cylinder("hub cavity", HUB_DIAMETER, HUB_DEPTH)
s3d.cut(gear, cavity)
slot_tool = s3d.at(s3d.box("slot cutter", slot_depth, slot_width, GEAR_THICKNESS), z=-GEAR_THICKNESS / 2)
slots = s3d.at(slot_tool, on=s3d.ring(TEETH, rib_center))
s3d.cut(gear, slots)
rib = s3d.at(s3d.box("reinforcing rib", slot_depth, rib_width, GEAR_THICKNESS), x=rib_center)
ribs = s3d.at(rib, on=[s3d.Frame(), s3d.Frame().turn(rz=90)])
s3d.join(gear, ribs)
s3d.chamfer(gear, CHAMFER_DIST)