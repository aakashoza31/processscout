import sand3d as s3d


def turntable_cabinet():
    cabinet_carcase = cabinet_carcase_body()
    rotating_plate = turntable(cabinet_carcase, "rotating_plate", x=0.04, y=-0.04, z=822)
    return s3d.assembly("turntable_cabinet", cabinet_carcase, rotating_plate)


def turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_plate = s3d.at(rotating_plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_plate, frame, kind="continuous")
    return rotating_plate


def cabinet_carcase_body():
    cabinet_side_1 = s3d.transform(cabinet_side("cabinet_side_1"), x=0.04, y=290.96, z=400)
    cabinet_side_2 = s3d.transform(cabinet_side("cabinet_side_2"), x=0.04, y=-291.04, z=400)
    cabinet_shelf = s3d.transform(block("cabinet_shelf", 600, 564, 18), x=0.04, y=-0.04, z=91)
    cabinet_top = s3d.transform(block("cabinet_top", 600, 600, 18), x=0.04, y=-0.04, z=809)
    turntable_plate_2 = s3d.transform(turntable_plate("turntable_plate_2"), x=0.04, y=-0.04, z=820)
    return s3d.group("cabinet_carcase", cabinet_side_1, cabinet_side_2, cabinet_shelf, cabinet_top, turntable_plate_2)


def cabinet_side(name):
    return block(name, 600, 18, 800)


def rotating_plate_body(name):
    rotating_plate_piece = s3d.transform(turntable_plate(f"{name}_piece"), x=0, y=0, z=2, rx=180, ry=0, rz=37.8)
    return s3d.group(name, rotating_plate_piece)


def turntable_plate(name, width=152.4, bore_d=120, rim_d=145.02, thickness=4):
    base_h = thickness / 2
    rim_h = thickness / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, width), base_h, both=True), z=-thickness / 4)
    rim = s3d.at(s3d.extrude("rim", s3d.circle(rim_d), rim_h, both=True), z=thickness / 4)
    s3d.hole(plate, bore_d, depth=thickness)
    s3d.hole(rim, bore_d, depth=rim_h)
    s3d.join(plate, rim)
    s3d.hole(plate, 5, on=s3d.grid(2, 2, width - 12, width - 12), depth=base_h)
    return plate


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)
