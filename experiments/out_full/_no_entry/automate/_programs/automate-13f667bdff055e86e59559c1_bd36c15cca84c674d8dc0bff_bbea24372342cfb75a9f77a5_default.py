import sand3d as s3d


def pivoting_linkage():
    fixed_support = fixed_support_body()
    upper_link = link(fixed_support, "upper_link", x=-483.59, y=33.97, z=380.97, rx=-90)
    lower_link = link(fixed_support, "lower_link", x=483.55, y=-34.07, z=4581.89, rx=90, rz=180)
    return s3d.assembly("pivoting_linkage", fixed_support, upper_link, lower_link)


def link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    link_body_obj = s3d.at(link_body(name), on=frame)
    s3d.joint(f"{name}_spin", link_body_obj, frame, kind="continuous")
    return link_body_obj


def fixed_support_body():
    pivot_link_1 = s3d.transform(pivot_link("fixed_support_pivot_link_1"), x=659.41, y=795.97, z=761.97, rx=180)
    pivot_link_3 = s3d.transform(pivot_link("fixed_support_pivot_link_3"), x=1626.55, y=727.93, z=4200.89, rx=180)
    return s3d.group("fixed_support", pivot_link_1, pivot_link_3)


def link_body(name):
    piece = s3d.transform(pivot_link(f"{name}_piece"), x=-1143, y=-381, z=-762, rx=90)
    return s3d.group(name, piece)


def pivot_link(name, w=3048, d=1524, h=1524, ear_t=254, pivot_d=381, hole_d=254, counter_d=406.4):
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, d / 2), h, both=True), y=d / 4)
    plate = mounting_bores(plate, w * 3 / 4, h / 2, hole_d, counter_d, ear_t)
    ear = pivot_ear(ear_t, d / 4, pivot_d)
    ear = s3d.at(ear, x=ear_t)
    other = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(plate, ear, other)


def mounting_bores(ob, pitch_x, pitch_z, diameter, counter_d, counter_depth):
    face = s3d.Frame((0, 0, 0), normal=(0, -1, 0))
    frames = s3d.grid(2, 2, pitch_x, pitch_z, on=face)
    return s3d.hole(ob, diameter, on=frames, cbore=(counter_d, counter_depth))


def pivot_ear(t, radius, bore):
    stem = s3d.at(s3d.extrude("ear", s3d.rect(t, radius), radius * 2, both=True), y=-radius / 2)
    end = s3d.at(s3d.extrude("round_end", s3d.circle(radius * 2), t, both=True), ry=90, y=-radius)
    stem = s3d.join(stem, end)
    return s3d.hole(stem, bore, on=s3d.Frame((-t / 2, -radius, 0), normal=(-1, 0, 0)))
