import sand3d as s3d


def four_bar_linkage():
    input_crank = input_crank_body()
    coupler_link = link(input_crank, "coupler_link", x=-138.47, y=-0.01, z=539.29, rx=-90, ry=-89.31)
    output_crank = crank_arm(coupler_link, "output_crank", x=-300, rx=-180)
    return s3d.assembly("four_bar_linkage", input_crank, coupler_link, output_crank)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    coupler_link = s3d.at(coupler_link_body(name), on=frame)
    s3d.joint(f"{name}_spin", coupler_link, frame, kind="continuous")
    return coupler_link


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    output_crank = s3d.at(output_crank_body(name), on=frame)
    s3d.joint(f"{name}_spin", output_crank, frame, kind="continuous")
    return output_crank


def input_crank_body():
    pivot_pin_1 = s3d.transform(pivot_pin("pivot_pin_1"), x=-138.47, y=-25.01, z=539.29)
    connecting_link_1 = s3d.transform(connecting_link("connecting_link_1"), x=11.53, y=-25.01, z=539.29)
    return s3d.group("input_crank", pivot_pin_1, connecting_link_1)


def coupler_link_body(name):
    pivot_pin_1 = s3d.transform(pivot_pin(f"{name}_pivot_pin_1"), x=-300, z=25, rx=90)
    pivot_pin_2 = s3d.transform(pivot_pin(f"{name}_pivot_pin_2"), z=25, rx=90)
    connecting_link_1 = s3d.transform(connecting_link(f"{name}_connecting_link"), x=-150, z=25, rx=90)
    return s3d.group(name, pivot_pin_1, pivot_pin_2, connecting_link_1)


def output_crank_body(name):
    pivot_pin_1 = s3d.transform(pivot_pin(f"{name}_pivot_pin"), z=25, rx=90, rz=-33.78)
    connecting_link_1 = s3d.transform(
        connecting_link(f"{name}_connecting_link"), x=-83.4, y=-124.68, z=25, rx=90, rz=56.22
    )
    return s3d.group(name, pivot_pin_1, connecting_link_1)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(80.0), 50.0, both=True), rx=90)


def connecting_link(name, length=400, width=50, height=100, bore_d=80, boss_d=100):
    end_offset = length / 2 - boss_d / 2
    body_length = length - boss_d
    body = s3d.extrude(name + "_body", s3d.rect(body_length, width), height, both=True)
    left = s3d.at(s3d.cylinder(name + "_boss", boss_d, width), x=-end_offset, rx=90, y=width / 2)
    right = s3d.at(s3d.cylinder(name + "_boss", boss_d, width), x=end_offset, rx=90, y=width / 2)
    link = s3d.join(body, left, right)
    s3d.hole(link, bore_d, on=[s3d.local(link, x=-end_offset, rx=90), s3d.local(link, x=end_offset, rx=90)])
    return link
