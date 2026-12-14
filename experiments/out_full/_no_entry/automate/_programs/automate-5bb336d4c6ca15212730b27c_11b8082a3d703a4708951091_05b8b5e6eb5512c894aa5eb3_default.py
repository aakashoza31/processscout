import math
import sand3d as s3d


def wall_vent_panel():
    vent_housing = vent_housing_body()
    nameplate_panel = nameplate(vent_housing, "nameplate_panel", x=0.04, y=91.57, z=232.45, rx=90, ry=80.75, rz=90)
    return s3d.assembly("wall_vent_panel", vent_housing, nameplate_panel)


def nameplate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    nameplate_panel = s3d.at(nameplate_panel_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", nameplate_panel, frame, kind="continuous")
    return nameplate_panel


def vent_housing_body():
    horizontal_frame_rail_1 = s3d.transform(
        block("horizontal_frame_rail_1", 577.85, 25.4, 12.7), x=0.04, y=142.37, z=213.4
    )
    slatted_vent_grille_piece = s3d.transform(slatted_vent_grille("slatted_vent_grille"), x=0.04, y=126.5, z=111.8)
    angled_top_rail_piece = s3d.transform(angled_top_rail("angled_top_rail"), x=0.04, y=148.72, z=191.18)
    side_cover_panel_1 = s3d.transform(block("side_cover_panel_1", 12.7, 88.9, 219.71), x=-295.24, y=110.62, z=109.9)
    horizontal_frame_rail_2 = s3d.transform(
        block("horizontal_frame_rail_2", 577.85, 25.4, 12.7), x=0.04, y=142.37, z=10.2
    )
    lower_hinge_strip_piece = s3d.transform(lower_hinge_strip("lower_hinge_strip"), x=0.04, y=123.32, z=226.1)
    side_cover_panel_2 = s3d.transform(block("side_cover_panel_2", 12.7, 88.9, 219.71), x=295.31, y=110.62, z=109.9)
    return s3d.group(
        "vent_housing",
        horizontal_frame_rail_1,
        slatted_vent_grille_piece,
        angled_top_rail_piece,
        side_cover_panel_1,
        horizontal_frame_rail_2,
        lower_hinge_strip_piece,
        side_cover_panel_2,
    )


def nameplate_panel_body(name):
    lower_crossbar = s3d.transform(
        block(f"{name}_lower_crossbar", 546.1, 12.7, 19.05), x=-15.87, y=-19.05, z=0, rx=0, ry=90, rz=0
    )
    vertical_frame_support_1 = s3d.transform(
        block(f"{name}_vertical_frame_support_1", 19.05, 12.7, 219.71), x=-15.87, y=-122.56, z=279.4, rx=90, ry=0, rz=0
    )
    rear_cover_panel = s3d.transform(
        block(f"{name}_rear_cover_panel", 571.5, 6.35, 219.71), x=-3.18, y=-122.55, z=0, rx=0, ry=90, rz=90
    )
    upper_hinge_strip_piece = s3d.transform(
        upper_hinge_strip(f"{name}_upper_hinge_strip"), x=-31.75, y=-6.35, z=0, rx=0, ry=-90, rz=-90
    )
    notched_crossbar_piece = s3d.transform(
        notched_crossbar(f"{name}_notched_crossbar"), x=-15.87, y=-215.9, z=0, rx=0, ry=-90, rz=180
    )
    vertical_frame_support_2 = s3d.transform(
        block(f"{name}_vertical_frame_support_2", 19.05, 12.7, 219.71), x=-15.87, y=-122.56, z=-279.4, rx=90, ry=0, rz=0
    )
    lettered_nameplate_piece = s3d.transform(
        lettered_nameplate(f"{name}_lettered_nameplate"), x=-31.75, y=-128.23, z=0.24, rx=0, ry=-90, rz=-90
    )
    return s3d.group(
        name,
        lower_crossbar,
        vertical_frame_support_1,
        rear_cover_panel,
        upper_hinge_strip_piece,
        notched_crossbar_piece,
        vertical_frame_support_2,
        lettered_nameplate_piece,
    )


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def slatted_vent_grille(name, width=577.85, thickness=6.35, height=215.9):
    plate = s3d.extrude(name, s3d.rect(width, height), thickness, both=True)
    cutter = s3d.extrude("opening", s3d.rect(width / 16, height / 24), thickness + 2, both=True)
    cutters = s3d.at(cutter, on=s3d.grid(10, 9, width * 0.092, height * 0.055))
    s3d.cut(plate, cutters)
    return s3d.at(plate, rx=90)


def angled_top_rail(name, length=577.85, width=12.7, height=31.75):
    section = s3d.poly(
        [(-height / 2, -width / 2), (-height / 2, width / 2), (height / 2, width / 2), (height / 2 - width, -width / 2)]
    )
    rail = s3d.extrude(name, section, length, both=True)
    return s3d.at(rail, ry=90)


def upper_hinge_strip(name, length=673.1, width=63.5, thickness=12.7):
    strip = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    return s3d.at(strip, z=thickness / 2)


def notched_crossbar(name, length=546.1, depth=12.7, height=19.05):
    bar = s3d.extrude(name, s3d.rect(length, depth), height, both=True)
    bore = s3d.extrude("bore", s3d.circle(depth), depth, both=True)
    bore = s3d.at(bore, rx=90)
    first = s3d.at(s3d.copy(bore), x=length / 2 - 38.1, z=6.48)
    second = s3d.at(s3d.copy(bore), x=length / 2 - 88.9, z=6.48)
    s3d.cut(bar, first, second)
    return bar


def lower_hinge_strip(name, length=673.1, width=63.5, thickness=12.7):
    return s3d.extrude(name, s3d.rect(length, width), thickness, both=True)


def lettered_nameplate(name, width=637.6, depth=12.7, height=229.9, title_size=80, caption_size=48):
    w, h = width / 2, height / 2
    outline = s3d.poly(
        [
            (-w + depth / 2, h),
            (w - depth / 2, h),
            s3d.spline(
                [(w - depth / 2, h), (w, h / 4), (w - depth / 2, -h / 2), (w, -h + depth / 2), (w - depth / 2, -h)]
            ),
            s3d.spline(
                [
                    (w - depth / 2, -h),
                    (w * 0.67, -h + depth / 2),
                    (w * 0.35, -h),
                    (w * 0.08, -h + depth / 2),
                    (-w * 0.06, -h),
                    (-w * 0.18, -h + depth / 2),
                    (-w * 0.44, -h),
                    (-w * 0.72, -h + depth / 2),
                    (-w + depth / 2, -h),
                ]
            ),
            s3d.spline(
                [(-w + depth / 2, -h), (-w, -h + depth / 2), (-w + depth / 2, -h / 2), (-w, h / 4), (-w + depth / 2, h)]
            ),
        ]
    )
    plate = s3d.extrude(name, outline, depth, both=True)
    plate = inscription(
        plate,
        "Gymnastics",
        title_size,
        -width / 30,
        height / 6,
        depth,
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    )
    plate = inscription(
        plate,
        "Your Name Here",
        caption_size,
        -width / 30,
        -height / 5,
        depth,
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    )
    return s3d.at(plate, rx=90)


def inscription(plate, wording, size, x, y, depth, font):
    letters = s3d.extrude("lettering", s3d.text(wording, size, font=font), depth * 2, both=True)
    return s3d.cut(plate, s3d.at(letters, x=x, y=y))
