import sand3d as s3d

HEX_OUTER_DIAMETER = 70.0
RESERVOIR_HEIGHT = 40.0
WALL_THICKNESS = 3.0
CHAMFER_DIST = 1.5
VALVE_DIAMETER = 12.0
VALVE_HEIGHT = 10.0
VALVE_HOLE_DIAMETER = 4.0
VALVE_HOLE_OFFSET = 5.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0

outer = s3d.extrude("Reservoir", s3d.polygon(6, HEX_OUTER_DIAMETER), RESERVOIR_HEIGHT)
inner_flat_radius = HEX_OUTER_DIAMETER / 2 * 0.866 - WALL_THICKNESS
inner_diameter = 2 * inner_flat_radius / 0.866
cavity = s3d.extrude("Cavity", s3d.polygon(6, inner_diameter), RESERVOIR_HEIGHT - 2 * WALL_THICKNESS)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.chamfer(outer, CHAMFER_DIST, edges="side")
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING, on=outer.face("top")), depth=RESERVOIR_HEIGHT)
valve = s3d.cylinder("Valve", VALVE_DIAMETER, VALVE_HEIGHT)
s3d.at(valve, z=RESERVOIR_HEIGHT)
s3d.hole(valve, VALVE_HOLE_DIAMETER, on=(VALVE_HOLE_OFFSET, 0))
s3d.join(outer, valve)