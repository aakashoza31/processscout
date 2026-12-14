import math
import sand3d as s3d


def four_link_linkage():
    base_carrier = base_carrier_body()
    rear_arm = coupler_link(base_carrier, "rear_arm", x=-46.5, y=-25.77, z=20.02, rx=180)
    front_arm = crank_arm(base_carrier, "front_arm", x=-46.5, y=27.67, z=20.02, rx=180)
    end_carriage = rocker_link(rear_arm, "end_carriage", x=53.44, rz=-43.76)
    return s3d.assembly("four_link_linkage", base_carrier, rear_arm, front_arm, end_carriage)


def base_carrier_body():
    piece = s3d.transform(base_link("base_link"), x=-46.5, y=1.6, z=10.02, rz=-90)
    return s3d.group("base_carrier", piece)


def coupler_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rear_arm = s3d.at(rear_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rear_arm, frame, kind="continuous")
    return rear_arm


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    front_arm = s3d.at(front_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", front_arm, frame, kind="continuous")
    return front_arm


def rocker_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    end_carriage = s3d.at(end_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", end_carriage, frame, kind="continuous")
    return end_carriage


def rear_arm_body(name):
    piece = s3d.transform(rear_link(f"{name}_piece"), x=26.07, z=10)
    return s3d.group(name, piece)


def front_arm_body(name):
    piece = s3d.transform(front_link(f"{name}_piece"), x=27.37, z=10, rz=180)
    return s3d.group(name, piece)


def end_carriage_body(name):
    piece = s3d.transform(end_link(f"{name}_piece"), x=26.07, z=10)
    return s3d.group(name, piece)


def base_link(name, length=60.88, thickness=8.74, height=20, bore_d=6.13, pitch=15, web_t=2.46, shoulder_x=20.67):
    eye_x = -length / 2 + thickness / 2
    pin_x = length / 2 - bore_d / 2
    web = s3d.at(s3d.extrude(name, s3d.rect(shoulder_x - eye_x, web_t), height, both=True), x=(shoulder_x + eye_x) / 2)
    web = fork_end(web, eye_x, thickness, bore_d, height, pitch)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(pin_x - shoulder_x, web_t), 2 * (height - pitch), both=True),
        x=(pin_x + shoulder_x) / 2,
    )
    pin = s3d.at(s3d.extrude("pin", s3d.circle(bore_d), height, both=True), x=pin_x)
    return s3d.join(web, tongue, pin)


def fork_end(part, x, diameter, bore, height, pitch):
    ear = s3d.at(s3d.extrude("ear", s3d.circle(diameter), height - pitch, both=True), x=x, z=-pitch / 2)
    upper = s3d.transform(s3d.copy(ear), mirror="z")
    part = s3d.join(part, ear, upper)
    part = s3d.hole(part, bore, on=s3d.Frame((x, 0, height / 2)))
    relief = s3d.at(s3d.extrude("relief", s3d.circle(diameter), 2 * pitch - height, both=True), x=x)
    return s3d.cut(part, relief)


def end_link(name, length=60.88, width=8.74, height=20, bore_d=6.13, web_thick=2.46, pitch=15, shoulder_x=20.67):
    eye_x = -length / 2 + width / 2
    pin_x = length / 2 - bore_d / 2
    leaf = height - pitch
    gap = height - 2 * leaf
    web = s3d.at(
        s3d.extrude(name, s3d.rect(shoulder_x - eye_x, web_thick), height, both=True), x=(shoulder_x + eye_x) / 2
    )
    web = middle_clearance(web, eye_x, width, gap)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(pin_x - shoulder_x, web_thick), gap, both=True), x=(pin_x + shoulder_x) / 2
    )
    pin = s3d.at(s3d.extrude("pin", s3d.circle(bore_d), height, both=True), x=pin_x)
    part = s3d.join(web, tongue, pin)
    return eye_leaves(part, eye_x, width, bore_d, height, leaf, pitch)


def middle_clearance(part, x, diameter, gap):
    return s3d.hole(part, diameter, on=s3d.Frame((x, 0, gap / 2)), depth=gap)


def eye_leaves(part, x, diameter, bore, height, leaf, pitch):
    lower = s3d.at(s3d.extrude("eye", s3d.circle(diameter), leaf, both=True), x=x, z=-pitch / 2)
    upper = s3d.transform(s3d.copy(lower), mirror="z")
    part = s3d.join(part, lower, upper)
    return s3d.hole(part, bore, on=s3d.Frame((x, 0, height / 2)), depth=height)


def rear_link(name, w=60.88, d=8.74, h=20, bore_d=6.13, pitch=15, web_t=2.46, shoulder_x=20.67):
    eye_x = -w / 2 + d / 2
    pin_x = w / 2 - bore_d / 2
    ear_t = h - pitch
    gap = h - 2 * ear_t
    web = s3d.at(s3d.extrude(name, s3d.rect(shoulder_x - eye_x, web_t), h, both=True), x=(shoulder_x + eye_x) / 2)
    web = clevis_relief(web, eye_x, d, gap)
    ear = s3d.at(s3d.cylinder("eye", d, ear_t), x=eye_x, z=-h / 2)
    upper = s3d.transform(s3d.copy(ear), mirror="z")
    neck = s3d.at(s3d.extrude("neck", s3d.rect(pin_x - shoulder_x, web_t), gap, both=True), x=(pin_x + shoulder_x) / 2)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(bore_d), h, both=True), x=pin_x)
    web = s3d.join(web, ear, upper, neck, pin)
    return eye_bore(web, eye_x, bore_d)


def clevis_relief(ob, x, diameter, gap):
    return s3d.hole(ob, diameter, depth=gap, on=s3d.Frame((x, 0, gap / 2)))


def eye_bore(ob, x, diameter):
    return s3d.hole(ob, diameter, on=s3d.Frame((x, 0, 0)))


def front_link(name, w=60.88, d=8.74, h=20, bore_d=6.13, hinge_d=8.74, pitch=15):
    web_d = d - 2 * 3.14
    web_len = w - 2 * 6.2
    web = s3d.extrude("web", s3d.rect(web_len, web_d), h, both=True)
    web = s3d.at(web, x=(-26.07 + 27.37) / 2)
    knuckles = []
    for z in (-h / 2, pitch / 3):
        ring = s3d.extrude("knuckle", s3d.circle(hinge_d), 5)
        ring = s3d.at(ring, x=-26.07, z=z)
        s3d.hole(ring, bore_d, on=(-26.07, 0), depth=5)
        knuckles.append(ring)
    shaft = s3d.extrude("shaft", s3d.circle(bore_d), h, both=True)
    shaft = s3d.at(shaft, x=27.37)
    s3d.join(web, knuckles, shaft)
    return web
