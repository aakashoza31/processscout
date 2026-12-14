import sand3d as s3d


def gear_train():
    input_rotor = input_rotor_body()
    output_rotor = gear(input_rotor, "output_rotor", x=-8.29, y=-3.42, z=-0.05)
    output_pin = pin(output_rotor, "output_pin", x=16.63, y=6.89, rx=-180)
    return s3d.assembly("gear_train", input_rotor, output_rotor, output_pin)


def gear(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    gear = s3d.at(output_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", gear, frame, kind="continuous")
    return gear


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin = s3d.at(output_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", pin, frame, kind="continuous")
    return pin


def input_rotor_body():
    part = part_16t2("input_rotor_piece")
    pin = s3d.transform(shaft_pin("input_rotor_shaft_pin_2"), x=-8.29, y=-3.42, z=12.45)
    return s3d.group("input_rotor", s3d.transform(part, x=-8.29, y=-3.42, z=12.95), pin)


def output_rotor_body(name):
    plate = s3d.transform(mounting_plate(f"{name}_mounting_plate"), x=8.31, y=3.45, z=1, rz=22.52)
    part = s3d.transform(part_25t(f"{name}_part_25t"), x=16.63, y=6.89, z=13, rx=180)
    return s3d.group(name, plate, part)


def output_pin_body(name):
    piece = s3d.transform(shaft_pin(f"{name}_piece"), z=-12.5)
    return s3d.group(name, piece)


def part_16t2(name, d=10, length=16, neck_d=7.45, bore_d=3, pitch=12.5):
    lower_h = length * 6 / 16
    neck_h = length * 9 / 16
    flange_h = length / 16
    lower = s3d.extrude(name, s3d.circle(d), lower_h, both=True)
    lower = s3d.at(lower, z=-length / 2 + lower_h / 2)
    neck = s3d.extrude("neck", s3d.circle(neck_d), neck_h, both=True)
    neck = s3d.at(neck, z=-length / 2 + lower_h + neck_h / 2)
    flange = s3d.extrude("flange", s3d.circle(d), flange_h, both=True)
    flange = s3d.at(flange, z=length / 2 - flange_h / 2)
    body = s3d.join(lower, neck, flange)
    s3d.hole(body, bore_d, depth=length)
    return body


def mounting_plate(name, w=48, d=50, t=2, bore_d=3, hole_pitch=18):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(2, 1, hole_pitch))
    return plate


def shaft_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(3.0), 25.0, both=True))


def part_25t(name, bore_d=4, base_d=20.15, base_h=10, top_d=14, top_h=6):
    base = s3d.at(s3d.extrude(name, s3d.circle(base_d), base_h, both=True), z=-3)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(top_d), top_h, both=True), z=5)
    body = s3d.join(base, boss)
    s3d.hole(body, bore_d)
    return body
