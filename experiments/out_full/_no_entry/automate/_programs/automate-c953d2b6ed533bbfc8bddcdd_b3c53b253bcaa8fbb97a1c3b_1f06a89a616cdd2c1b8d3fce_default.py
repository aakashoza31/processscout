import math
import sand3d as s3d


def seven_pin_connector():
    male_housing = male_housing_body()
    sliding_receptacle = receptacle(male_housing, "sliding_receptacle", x=2, y=5.98, z=27.51)
    return s3d.assembly("seven_pin_connector", male_housing, sliding_receptacle, sliding_receptacle=sliding_receptacle)


def receptacle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_receptacle = s3d.at(sliding_receptacle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_receptacle, frame, kind="prismatic", range=(-34.2, 0))
    return sliding_receptacle


def male_housing_body():
    male_connector_piece = s3d.transform(male_connector("male_connector"), y=0.93, z=13.76)
    return s3d.group("male_housing", male_connector_piece)


def sliding_receptacle_body(name):
    female_receptacle_piece = s3d.transform(female_receptacle(f"{name}_piece"), x=-2, y=-6, z=15.26)
    return s3d.group(name, female_receptacle_piece)


def male_connector(name, w=16, d=26.9, h=27.5, wall=2, base_h=16, nose_h=11.5, pitch=4, bore=2.5, lip_depth=2.5):
    shift = -0.7
    end_y = -6.95
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d - 1.4, r=wall), base_h), y=shift, z=-h / 2)
    base = socket_cavity(base, w - 2 * wall, d - 1.4 - 2 * wall, base_h - 3.2, wall, shift, -h / 2)
    lip = s3d.at(
        s3d.extrude("key", s3d.rect(w - 3 * wall, 2 * wall, chamfer=wall / 2), lip_depth),
        y=d / 2 - wall,
        z=h / 2 - nose_h - lip_depth,
    )
    base = s3d.join(base, lip)
    shroud = s3d.at(s3d.extrude("shroud", nose_outline(pitch / 2, end_y, pitch), nose_h), z=h / 2 - nose_h)
    inner = s3d.at(s3d.extrude("inside", nose_outline(pitch / 2, end_y, pitch - 1), nose_h), z=h / 2 - nose_h)
    shroud = s3d.cut(shroud, inner)
    base = s3d.join(base, shroud)
    frames = s3d.grid(2, 3, pitch, pitch, on=s3d.Frame((0, end_y + pitch, h / 2 - nose_h)))
    tubes = s3d.at(s3d.cylinder("sockets", 3.6, nose_h), on=frames)
    last = s3d.at(s3d.cylinder("socket", 3.6, nose_h), x=pitch / 2, y=end_y + 3 * pitch, z=h / 2 - nose_h)
    base = s3d.join(base, tubes, last)
    base = s3d.hole(
        base, bore, on=s3d.grid(2, 3, pitch, pitch, on=s3d.Frame((0, end_y + pitch, h / 2))), depth=nose_h + 3.2
    )
    base = s3d.hole(base, bore, on=s3d.Frame((pitch / 2, end_y + 3 * pitch, h / 2)), depth=nose_h + 3.2)
    return base


def socket_cavity(ob, width, length, depth, radius, y, z):
    tool = s3d.at(s3d.extrude("socket_cavity", s3d.rect(width, length, r=radius), depth), y=y, z=z)
    return s3d.cut(ob, tool)


def nose_outline(x, y, radius):
    return s3d.poly(
        [
            (-x, y - radius),
            (x, y - radius),
            s3d.arc(center=(x, y), r=radius, start=270, end=360),
            (x + radius, y + 3 * 2 * x),
            s3d.arc(center=(x, y + 3 * 2 * x), r=radius, start=0, end=135),
            (-x - radius / 2**0.5, y + 2 * 2 * x + radius / 2**0.5),
            s3d.arc(center=(-x, y + 2 * 2 * x), r=radius, start=135, end=180),
            (-x - radius, y),
            s3d.arc(center=(-x, y), r=radius, start=180, end=270),
        ]
    )


def female_receptacle(
    name,
    w=16,
    d=25.5,
    h=16.5,
    corner=3,
    pitch=4,
    island_r=2.75,
    gap=1.75,
    roof=5,
    bore=2.2,
    socket=3.8,
    tab=1.4,
    zdatum=0.12,
):
    ztop = h / 2 + zdatum
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True), y=(d / 2 - 3 * pitch) / 3, z=zdatum)
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(w - 2 * corner, tab + corner), roof),
        y=d / 2 + (d / 2 - 3 * pitch) / 3 + (tab - corner) / 2,
        z=ztop - roof,
    )
    body = s3d.join(body, tongue)
    body = underside(body, pitch, island_r, gap, h - roof, ztop - h)
    body = contacts(body, pitch, bore, socket, roof, h, ztop)
    return body


def outline(pitch, radius):
    a = pitch / 2
    q = radius / math.sqrt(2)
    return s3d.poly(
        [
            (-a - radius, -pitch - a),
            s3d.arc(center=(-a, -pitch - a), r=radius, start=180, end=270),
            (a, -pitch - a - radius),
            s3d.arc(center=(a, -pitch - a), r=radius, start=270, end=360),
            (a + radius, pitch + a),
            s3d.arc(center=(a, pitch + a), r=radius, start=0, end=135),
            (-a - q, a + q),
            s3d.arc(center=(-a, a), r=radius, start=135, end=180),
        ]
    )


def underside(ob, pitch, radius, gap, depth, bottom):
    outside = s3d.at(s3d.extrude("recess", outline(pitch, radius + gap), depth), z=bottom)
    inside = s3d.at(s3d.extrude("core", outline(pitch, radius), depth + gap), z=bottom - gap / 2)
    return s3d.cut(ob, s3d.cut(outside, inside))


def contacts(ob, pitch, bore, socket, roof, height, top):
    frames = s3d.grid(2, 3, pitch, pitch, on=s3d.Frame((0, -pitch / 2, top)))
    extra = s3d.Frame((pitch / 2, pitch * 1.5, top))
    ob = s3d.hole(ob, bore, on=frames)
    ob = s3d.hole(ob, bore, on=extra)
    lower = s3d.grid(2, 3, pitch, pitch, on=s3d.Frame((0, -pitch / 2, top - roof)))
    ob = s3d.hole(ob, socket, depth=height - roof, on=lower)
    return s3d.hole(ob, socket, depth=height - roof, on=s3d.Frame((pitch / 2, pitch * 1.5, top - roof)))
