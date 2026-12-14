import sand3d as s3d

LENGTH = 125.0
WIDTH = 80.0
HEIGHT = 45.0
WALL = 3.0
BOTTOM = 3.0
body = s3d.box("enclosure", LENGTH, WIDTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", LENGTH - 2 * WALL, WIDTH - 2 * WALL, HEIGHT), z=BOTTOM)
s3d.cut(body, cavity)
front = s3d.at(s3d.box("front slot", 75.0, WALL + 4.0, 6.0), y=-WIDTH / 2, z=27.5)
rear = s3d.at(s3d.box("rear slot", 84.0, WALL + 4.0, 10.0), y=WIDTH / 2, z=31.0)
sides = s3d.at(s3d.box("side slots", WALL + 4.0, 55.0, 6.0), on=s3d.grid(2, 1, LENGTH).turn(rz=90), z=27.5)
small = s3d.at(s3d.box("small slots", 10.0, WALL + 4.0, 3.0), on=s3d.grid(3, 1, 27.0), y=-WIDTH / 2, z=14.0)
s3d.cut(body, front, rear, sides, small)
panel = s3d.at(s3d.box("floor panel", 54.0, 40.0, 2.0), y=7.5, z=BOTTOM)
divider = s3d.at(s3d.box("divider", 3.0, 31.0, 24.0), x=-25.0, y=18.0, z=BOTTOM)
crossbar = s3d.at(s3d.box("crossbar", 58.0, 3.0, 5.0), x=-8.0, y=25.0, z=39.0)
boss = s3d.at(s3d.box("floor boss", 10.0, 6.0, 4.0), x=7.0, y=8.0, z=BOTTOM + 2.0)
mounts = s3d.at(s3d.box("mounts", 10.0, 10.0, 6.0), on=[s3d.Frame((-51.0,29.5,0)), s3d.Frame((51.0,29.5,0)), s3d.Frame((51.0,-22.5,0)), s3d.Frame((-27.0,-8.5,0))], z=BOTTOM)
rear_boss = s3d.at(s3d.box("rear boss", 10.0, 10.0, 1.5), y=45.0, z=HEIGHT-1.5)
s3d.join(body, panel, divider, crossbar, boss, mounts, rear_boss)
s3d.hole(body, 2.0, on=[s3d.Frame((-51.0,29.5,BOTTOM)), s3d.Frame((51.0,29.5,BOTTOM)), s3d.Frame((51.0,-22.5,BOTTOM)), s3d.Frame((-27.0,-8.5,BOTTOM))], depth=10.0)
s3d.hole(body, 3.0, on=[s3d.Frame((22.84,-17.5,0)), s3d.Frame((40.16,-17.5,0))], depth=7.0)
s3d.hole(body, 2.5, on=(0,42.5), depth=5.0)
