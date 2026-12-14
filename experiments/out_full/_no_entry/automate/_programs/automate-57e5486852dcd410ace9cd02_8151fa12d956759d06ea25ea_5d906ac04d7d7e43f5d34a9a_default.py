import sand3d as s3d


def roller_linkage():
    hollow_cylinder = hollow_cylinder_body()
    slider = sliding_slider(hollow_cylinder, "slider", x=39.48, y=86.37, z=6.3, rx=-90)
    return s3d.assembly("roller_linkage", hollow_cylinder, slider, hollow_cylinder=hollow_cylinder, slider=slider)


def sliding_slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slider = s3d.at(slider_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", slider, frame, kind="prismatic", range=(-65.2, 3.4))
    return slider


def hollow_cylinder_body():
    roller_piece = s3d.transform(roller("roller"), x=-34.45, y=8.04, z=80.1)
    cube_1 = s3d.transform(block("cube_1", 12.7, 12.7, 12.7), x=14.9, y=36.76, z=68.46)
    cube_2 = s3d.transform(block("cube_2", 12.7, 12.7, 12.7), x=9.46, y=75.68, z=72.87)
    bar_1 = s3d.transform(block("bar_1", 63.5, 12.7, 12.7), x=39.48, y=54.62, z=6.3, rz=90)
    bar_2 = s3d.transform(block("bar_2", 63.5, 12.7, 12.7), x=9.46, y=50.28, z=72.87)
    cube_3 = s3d.transform(block("cube_3", 12.7, 12.7, 12.7), x=-2.31, y=24.88, z=60.4)
    slider_rod_2 = s3d.transform(slider_rod("slider_rod_2"), x=8.51, y=-34.36, z=65.16)
    return s3d.group("hollow_cylinder_body", roller_piece, cube_1, cube_2, bar_1, bar_2, cube_3, slider_rod_2)


def slider_body(name):
    piece = s3d.transform(slider_rod(f"{name}_piece"), x=6.35, y=-25.4, z=-55.51, rx=90)
    return s3d.group(name, piece)


def roller(
    name,
    width=60.77,
    length=115.6,
    diameter=30.48,
    barrel_length=101.6,
    bore_d=25.4,
    bore_depth=99.06,
    tab_depth=16.54,
    tab_thickness=7.16,
):
    axis_x = -width / 2 + diameter / 2
    barrel_y = (barrel_length - length) / 2
    body = s3d.extrude(name, s3d.circle(diameter), barrel_length, both=True)
    body = s3d.at(body, rx=90, x=axis_x, y=barrel_y)
    bore_roller(body, bore_d, bore_depth, axis_x, -length / 2)
    tab_width = width - diameter / 2
    tab = s3d.at(
        s3d.box("tab", tab_width, tab_depth, tab_thickness),
        x=axis_x + tab_width / 2,
        y=(length - tab_depth) / 2,
        z=-tab_thickness,
    )
    return s3d.join(body, tab)


def bore_roller(body, diameter, depth, x, y):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((x, y, 0), normal=(0, -1, 0)))


def block(name, sx=12.7, sy=12.7, sz=12.7):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def slider_rod(name, diameter=25.4, length=101.6, tab_thickness=2.54, tab_height=5.08):
    shaft = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    shaft = s3d.at(shaft, x=-diameter / 4, y=tab_thickness / 2, rx=90)
    return end_tab(shaft, diameter, length, tab_thickness, tab_height)


def end_tab(shaft, width, length, thickness, height):
    tab = s3d.extrude("end_tab", s3d.rect(width, thickness), height)
    tab = s3d.at(tab, x=width / 4, y=-length / 2)
    return s3d.join(shaft, tab)
