import sand3d as s3d


def rotating_linkage():
    fixed_base = fixed_base_body()
    first_link = crank_arm(fixed_base, "first_link", x=0.02, y=0.02, z=1.03, rz=27.24)
    second_link = coupler_link(first_link, "second_link", x=50, z=2, rx=-180, rz=15.49)
    return s3d.assembly("rotating_linkage", fixed_base, first_link, second_link)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(first_link_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def coupler_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(second_link_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def fixed_base_body():
    pivot = s3d.transform(rod("fixed_base_pivot_pin", d=10, length=5), x=0.02, y=0.02, z=2.53)
    washer = s3d.transform(tube("fixed_base_large_washer", d=60, length=1, bore=10), x=0.02, y=0.02, z=0.53)
    plate = s3d.transform(base_plate("fixed_base_base_plate"), x=0.02, y=0.02, z=0.53)
    cap = s3d.transform(rod("fixed_base_spacer_cap_2", d=15, length=3), x=0.02, y=0.02, z=6.53)
    return s3d.group("fixed_base", pivot, washer, plate, cap)


def first_link_body(name):
    link = s3d.transform(connecting_link(f"{name}_connecting_link"), x=25, z=1)
    washer = s3d.transform(tube(f"{name}_small_washer", d=40, length=1, bore=10), x=50, z=0.5)
    return s3d.group(name, link, washer)


def second_link_body(name):
    cap = s3d.transform(rod(f"{name}_spacer_cap", d=15, length=3), z=-3.5)
    link = s3d.transform(connecting_link(f"{name}_connecting_link"), x=25, z=-1, rx=180)
    pin = s3d.transform(rod(f"{name}_end_pin", d=10, length=4))
    return s3d.group(name, cap, link, pin)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def base_plate(name, w=200, d=200, t=1, bore_d=60):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(plate, bore_d)
    return plate


def connecting_link(name, length=75, width=25, thickness=2, bore_d=10):
    spacing = length - width
    web_depth = width / 2
    web_y = -width / 4
    web = s3d.at(s3d.extrude(name, s3d.rect(spacing, web_depth), thickness, both=True), y=web_y)
    boss = s3d.extrude("boss", s3d.circle(width), thickness, both=True)
    left = s3d.at(boss, x=-spacing / 2)
    right = s3d.transform(s3d.copy(left), mirror="x")
    s3d.join(web, left, right)
    s3d.hole(web, bore_d, on=s3d.grid(2, 1, spacing))
    return web
