import sand3d as s3d
import math


def garden_shed():
    top_panel = top_panel_body()
    sliding_wall = wall(top_panel, "sliding_wall", x=-970.96, y=-4.8, z=0.02, ry=90)
    return s3d.assembly("garden_shed", top_panel, sliding_wall)


def wall(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_wall = s3d.at(sliding_wall_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_wall, frame, kind="prismatic", range=(-1484.7, 0))
    return sliding_wall


def top_panel_body():
    top_panel_piece = s3d.transform(
        block("top_panel_piece", 1219.2, 882.65, 9.53), x=-716.96, y=-0.04, z=1974.89, rx=90
    )
    long_wall_stud_1 = s3d.transform(
        block("top_panel_long_wall_stud_1", 76.2, 9.53, 1524), x=-572.49, y=-0.04, z=762.02
    )
    gable_side_panel_1 = s3d.transform(gable_side_panel("top_panel_gable_side_panel_1"), x=-970.96, y=-0.04, z=457.22)
    gable_side_panel_2 = s3d.transform(
        gable_side_panel("top_panel_gable_side_panel_2"), x=-970.96, y=-0.04, z=1071.59, rx=180, rz=180
    )
    short_wall_stud_2 = s3d.transform(
        block("top_panel_short_wall_stud_2", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=1976.54, ry=90
    )
    short_wall_stud_3 = s3d.transform(
        block("top_panel_short_wall_stud_3", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=1895.57, ry=90
    )
    long_wall_stud_2 = s3d.transform(
        block("top_panel_long_wall_stud_2", 76.2, 9.53, 1524), x=-410.54, y=-0.04, z=762.02
    )
    short_wall_stud_4 = s3d.transform(
        block("top_panel_short_wall_stud_4", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=1652.64, ry=90
    )
    short_wall_stud_5 = s3d.transform(
        block("top_panel_short_wall_stud_5", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=1733.62, ry=90
    )
    long_wall_stud_3 = s3d.transform(
        block("top_panel_long_wall_stud_3", 76.2, 9.53, 1524), x=-329.56, y=-0.04, z=762.02
    )
    short_wall_stud_6 = s3d.transform(
        block("top_panel_short_wall_stud_6", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=2138.49, ry=90
    )
    short_wall_stud_7 = s3d.transform(
        block("top_panel_short_wall_stud_7", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=2219.47, ry=90
    )
    short_wall_stud_8 = s3d.transform(
        block("top_panel_short_wall_stud_8", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=1814.59, ry=90
    )
    long_wall_stud_4 = s3d.transform(
        block("top_panel_long_wall_stud_4", 76.2, 9.53, 1524), x=-248.59, y=-0.04, z=762.02
    )
    long_wall_stud_5 = s3d.transform(
        block("top_panel_long_wall_stud_5", 76.2, 9.53, 1524), x=-491.51, y=-0.04, z=762.02
    )
    short_wall_stud_9 = s3d.transform(
        block("top_panel_short_wall_stud_9", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=2057.52, ry=90
    )
    short_wall_stud_10 = s3d.transform(
        block("top_panel_short_wall_stud_10", 76.2, 9.53, 1092.2), x=704.21, y=-0.04, z=2300.44, ry=90
    )
    return s3d.group(
        "top_panel_body",
        top_panel_piece,
        long_wall_stud_1,
        gable_side_panel_1,
        gable_side_panel_2,
        short_wall_stud_2,
        short_wall_stud_3,
        long_wall_stud_2,
        short_wall_stud_4,
        short_wall_stud_5,
        long_wall_stud_3,
        short_wall_stud_6,
        short_wall_stud_7,
        short_wall_stud_8,
        long_wall_stud_4,
        long_wall_stud_5,
        short_wall_stud_9,
        short_wall_stud_10,
    )


def sliding_wall_body(name):
    back_panel_piece = s3d.transform(back_panel(f"{name}_back_panel"), x=-1071.58, y=4.76, z=1713.27, ry=90)
    front_panel_piece = s3d.transform(
        block(f"{name}_front_panel", 1168.4, 9.53, 609.6), x=-304.8, y=4.76, z=1713.27, ry=90
    )
    short_wall_stud_piece = s3d.transform(
        block(f"{name}_short_wall_stud", 76.2, 9.53, 1092.2), x=-1571.65, y=4.76, z=1675.17
    )
    return s3d.group(name, back_panel_piece, front_panel_piece, short_wall_stud_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def back_panel(name, w=1168.4, t=9.525, h=914.4, hole_d=1.5875):
    panel = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    s3d.hole(panel, hole_d, on=s3d.bbox(panel, "+Y"))
    return panel


def gable_side_panel(name, w=711.2, t=9.525, h=914.4):
    rise = w * 0.39 / 0.92
    top_left = h / 2 - rise
    bore = 2 * math.sqrt(47.5 / math.pi)
    outline = s3d.poly([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, top_left)])
    panel = s3d.extrude(name, outline, t, both=True)
    s3d.transform(panel, rx=90)
    s3d.hole(panel, bore, on=panel.face("+Y"))
    return panel
