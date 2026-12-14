import sand3d as s3d


def four_post_press():
    part_c = part_c_body()
    moving_platen = platen(part_c, "moving_platen", x=139.74, y=127.04, z=814.4)
    return s3d.assembly("four_post_press", part_c, moving_platen, moving_platen=moving_platen)


def platen(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_platen = s3d.at(moving_platen_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_platen, frame, kind="prismatic", range=(-789, 467.8))
    return moving_platen


def part_c_body():
    support_flange_1 = s3d.transform(support_flange("support_flange_1"), x=-114.26, y=-126.96, z=57.12)
    side_panel_1 = s3d.transform(block("side_panel_1", 1282.19, 508, 25.4), x=12.74, y=266.74, z=641.06, ry=90, rz=90)
    side_panel_2 = s3d.transform(block("side_panel_2", 1282.19, 508, 25.4), x=12.74, y=-266.66, z=641.06, ry=90, rz=90)
    rear_panel = s3d.transform(block("rear_panel", 1282.19, 558.8, 25.4), x=-253.96, y=0.04, z=641.06, ry=90)
    support_flange_2 = s3d.transform(support_flange("support_flange_2"), x=139.74, y=127.04, z=1225.01, rx=180)
    guide_tube_1 = s3d.transform(guide_tube("guide_tube_1"), x=-114.26, y=-126.96, z=641.06)
    press_platen_1 = s3d.transform(press_platen("press_platen_1"), x=12.74, y=0.04, z=12.67)
    support_flange_3 = s3d.transform(support_flange("support_flange_3"), x=-114.26, y=127.04, z=1225.01, rx=180)
    support_flange_4 = s3d.transform(support_flange("support_flange_4"), x=-114.26, y=-126.96, z=1225.01, rx=180)
    guide_tube_2 = s3d.transform(guide_tube("guide_tube_2"), x=-114.26, y=127.04, z=641.06)
    guide_tube_3 = s3d.transform(guide_tube("guide_tube_3"), x=139.74, y=-126.96, z=641.06)
    support_flange_5 = s3d.transform(support_flange("support_flange_5"), x=139.74, y=127.04, z=57.12)
    support_flange_6 = s3d.transform(support_flange("support_flange_6"), x=-114.26, y=127.04, z=57.12)
    guide_tube_4 = s3d.transform(guide_tube("guide_tube_4"), x=139.74, y=127.04, z=641.06)
    support_flange_7 = s3d.transform(support_flange("support_flange_7"), x=139.74, y=-126.96, z=1225.01, rx=180)
    support_flange_8 = s3d.transform(support_flange("support_flange_8"), x=139.74, y=-126.96, z=57.12)
    press_platen_3 = s3d.transform(press_platen("press_platen_3"), x=12.74, y=0.04, z=1269.46)
    return s3d.group(
        "part_c_body",
        support_flange_1,
        side_panel_1,
        side_panel_2,
        rear_panel,
        support_flange_2,
        guide_tube_1,
        press_platen_1,
        support_flange_3,
        support_flange_4,
        guide_tube_2,
        guide_tube_3,
        support_flange_5,
        support_flange_6,
        guide_tube_4,
        support_flange_7,
        support_flange_8,
        press_platen_3,
    )


def moving_platen_body(name):
    moving_platen_piece = s3d.transform(press_platen(f"{name}_piece"), x=-127, y=-127, z=-12.7)
    return s3d.group(name, moving_platen_piece)


def support_flange(
    name, flange_d=228.6, thickness=26.16, upper_d=133.1, bore_d=114.76, hole_d=19.05, hole_radius=94.61
):
    plate = s3d.at(s3d.extrude(name, s3d.circle(flange_d), thickness, both=True), z=-18.67)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(upper_d), 37.34, both=True), z=13.08)
    s3d.join(plate, boss)
    s3d.hole(plate, hole_d, on=s3d.ring(8, hole_radius), depth=thickness)
    s3d.hole(plate, bore_d, depth=63.5)
    return plate


def block(name, sx=1282.19, sy=508, sz=25.4):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def guide_tube(name):
    ob = s3d.extrude(name, s3d.circle(114.76), 1219.2, both=True)
    s3d.hole(ob, 108.41)
    return s3d.at(ob)


def press_platen(name, w=508, d=508, t=25.4, bore_d=114.76, pattern_r=179.61):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.ring(4, pattern_r, start=45))
    return plate
