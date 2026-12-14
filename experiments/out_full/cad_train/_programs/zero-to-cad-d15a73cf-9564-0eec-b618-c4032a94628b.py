import sand3d as s3d
MOUNT_WIDTH = 80.0
MOUNT_LENGTH = 90.0
MOUNT_HEIGHT = 75.0
STEP_HEIGHT = 20.0
WALL_THICKNESS = 5.0
TOP_THICKNESS = 8.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 40.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 30.0

outer_levels = [(0, 80, 90), (20, 70, 80), (40, 60, 70), (67, 50, 60), (75, 50, 60)]
outer_sections = [s3d.at(s3d.rect(w, d), z=z) for z, w, d in outer_levels]
shell = s3d.loft("MountShell", *outer_sections)
inner_levels = [(5, 67.5, 77.5), (20, 60, 70), (40, 50, 60), (67, 40, 50), (75, 40, 50)]
inner_sections = [s3d.at(s3d.rect(w, d), z=z) for z, w, d in inner_levels]
cavity = s3d.loft("Cavity", *inner_sections)
s3d.cut(shell, cavity)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=TOP_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="all")
s3d.join(shell, boss)
s3d.hole(shell, HOLE_DIAMETER, depth=MOUNT_HEIGHT + BOSS_HEIGHT + WALL_THICKNESS, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))