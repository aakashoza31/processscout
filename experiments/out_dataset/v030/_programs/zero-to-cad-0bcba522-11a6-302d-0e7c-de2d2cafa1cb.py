import sand3d as s3d
import math

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
BOSS_DIAMETER = 30.0
BOSS_DEPTH = 2.0
DOWEL_HOLE_DIAMETER = 2.7
DOWEL_COUNT = 5
DOWEL_SPACING = 6.0
CHAMFER_DIST = 0.5
RIB_THICKNESS = 2.0
RIB_HEIGHT = 2.5
RIB_SPACING = 10.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 8.0

panel = s3d.at(s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS), z=RIB_HEIGHT / 2)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, PANEL_HEIGHT - 2 * MOUNT_HOLE_OFFSET, RIB_HEIGHT), on=[s3d.Frame((-30, 0, 0)), s3d.Frame((-18, 0, 0)), s3d.Frame((-6, 0, 0)), s3d.Frame((6, 0, 0)), s3d.Frame((18, 0, 0))])
s3d.join(panel, ribs)
s3d.hole(panel, BOSS_DIAMETER, depth=BOSS_DEPTH, on=panel.face("top"))
s3d.hole(panel, DOWEL_HOLE_DIAMETER, on=s3d.grid(DOWEL_COUNT, 1, DOWEL_SPACING).move(z=PANEL_THICKNESS + RIB_HEIGHT))
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((32, 22, PANEL_THICKNESS + RIB_HEIGHT)), s3d.Frame((-32, 22, PANEL_THICKNESS + RIB_HEIGHT)), s3d.Frame((-32, -22, PANEL_THICKNESS + RIB_HEIGHT)), s3d.Frame((32, -22, PANEL_THICKNESS + RIB_HEIGHT))])
cutout_profile = s3d.poly([(-20, -15), (-5, -15), s3d.arc(center=(-10, -10), r=math.sqrt(29), start=-45, end=90), (-20, -5), s3d.arc(center=(-20, -10), r=5, start=90, end=270)])
s3d.pocket(panel, cutout_profile, depth=1, on=panel.face("top"))
s3d.chamfer(panel, CHAMFER_DIST, edges="side", angle=10)