import sand3d as s3d


def shaft_with_bushings():
    first_bushing = first_bushing_body()
    part_b_body = spinning_body(first_bushing, "part_b_body", x=-87.2, z=15.9, ry=-90)
    second_bushing = spinning_bushing(part_b_body, "second_bushing", z=-71.93)
    return s3d.assembly("shaft_with_bushings", first_bushing, part_b_body, second_bushing)


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    part_b_body = s3d.at(part_b_body_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", part_b_body, frame, kind="continuous")
    return part_b_body


def spinning_bushing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    second_bushing = s3d.at(second_bushing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", second_bushing, frame, kind="continuous")
    return second_bushing


def first_bushing_body():
    bushing_1 = s3d.transform(bushing("bushing_1"), x=-82.22, y=0, z=15.9, rx=0, ry=0, rz=90)
    return s3d.group("first_bushing", bushing_1)


def part_b_body_body(name):
    piece = s3d.transform(shaft(f"{name}_piece"), x=0, y=0, z=-87.2, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def second_bushing_body(name):
    piece = s3d.transform(bushing(f"{name}_piece"), x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def bushing(name):
    ob = s3d.extrude(name, s3d.circle(31.75), 9.95, both=True)
    s3d.hole(ob, 12.7)
    return s3d.at(ob, rx=90)


def shaft(name, d=12.7, length=174.41, step_d=11.18, step_len=1.3):
    main = s3d.at(s3d.extrude("main", s3d.circle(d), length, both=True), rx=90)
    neck = s3d.at(s3d.extrude("neck", s3d.circle(step_d), step_len, both=True), rx=90, y=21.4)
    return s3d.join(main, neck)
