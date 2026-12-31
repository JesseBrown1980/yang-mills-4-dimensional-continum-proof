"""Lower bound of log Z(4;4,4,4) by open boxes with raised couplings (Review 85; note of Review 132, section 6), written again from the formulas."""
from graph2 import loops, tail
from num import UN, V, W1, Weight, ln, root_k, total

N = 14
TINY = V(0, W1 >> 80)


def ring(step, loop):
    """four steps round a square with free ends: trace of (K W)^4 on the characters of the square; step[n] = weight of one step, loop = closed plaquettes"""
    r = range(N)
    w = [[total(loop.a[c]*(c+1) for c in range(abs(i-j), i+j+1, 2)) for j in r] for i in r]
    m = [[step[i]*w[i][j] for j in r] for i in r]
    two = [[total(m[i][k]*m[k][j] for k in r) for j in r] for i in r]
    return total(two[i][j]*two[j][i] for i in r for j in r)+TINY


def top(a, c2, cjc, j2):
    """(a c; c J) positive with |J| <= j: largest eigenvalue <= a + c2/a + cJc/a^2 + c2 j^2/(a^2 (a-j)); returns the bound of the trace of the 4th power"""
    j = j2.rt().top()
    lam = (a+c2.by(a)+cjc.by(a.sq())+(c2*j2).by(a.sq()*(a-j))).top()
    return (lam.pw(4)+(j2+c2.sq().by(a.sq())).sq()).top()


def around(main, j2, rest):
    """c J c for c = (plaquettes) + (rest)"""
    return (main.top().rt()+(j2.rt().top()*rest.plus()).top().rt()).sq().top()


def ladder(w, s, dw):
    """upper bound of Z(I,4,4): planes with the short side at w, long plane at s (s >= w); dw = weight at twice the coupling w"""
    f4 = dw.c0.by(w.c0.sq()).pw(4)
    p, line = w.u.sq()*s.u.sq(), s.u.pw(4)
    c2 = ring([(w.a[n]*s.a[n]).sq() for n in range(N)], w)-1
    big = tail([(s.a[n].sq()*(n+1)) for n in range(s.TOP)], 8, (2, 4), (0,))
    six = loops((2, 4), (0,), 6)                          # single loops, sup |chi_1|^2 = 4
    j2 = (f4*(p.sq()*(1+3*dw.a[2])*4+line.sq()*2+(w.u.sq()*line).sq()*(4*six)+big)).top()
    main = (p*2*w.u).sq()*((1+3*w.a[2])*4+(2*w.u).sq()*12)
    return top(V(W1), c2.top(), around(main, j2, c2-p*4*(2*w.u).sq()), j2)


def torus(w, lad, dw):
    """upper bound of Z(4,4,4) at the coupling w; lad = upper bound of Z(I,4,4) there"""
    f16, r = dw.c0.by(w.c0.sq()).pw(16), range(w.TOP)
    a = total(w.a[n].pw(16) for n in r)+TINY
    one = total(w.a[n].pw(15)*w.a1[n]*2 for n in r)+TINY
    same = total(w.a[n].pw(15)*w.a2[n]*4 for n in r)+TINY
    other = total(w.a[n].pw(14)*(w.a1[n]*2).sq() for n in r)+TINY
    full = total(dw.a[n].pw(16) for n in r)+TINY
    u4, u8 = w.u.pw(4), w.u.pw(8)
    faces = total(dw.a[n].pw(15)*dw.a2[n]*4 for n in r)+TINY
    lines = full+total(dw.a[n].pw(16) for n in range(1, w.TOP))+TINY      # chi_1(line)^2 = 1 + chi_2(line), and the same with neighbouring labels
    big = tail([w.a[n].sq()*(n+1)*root_k(n+1, 1, 4) for n in r], 8, (4, 4))
    j2 = (f16*(u8*faces*16+u8*lines*8+(w.u.pw(12)*(4*loops((4, 4), (), 6))+big)*full)).top()
    c2 = (lad-a.sq()).top()
    main = (u4*one).sq()*(same*16+other*240)
    return top(a, c2, around(main, j2, c2-u4*one.sq()*16), j2)


def low(p, q):
    """lower bound of log Z(4;4,4,4), all plaquette weights normalised to mean 1"""
    w = Weight(p, q)
    d = (w.u.pw(5)*4).lo >> (UN-24)                          # shift of the trial coupling, about 4 u^5, unit 2^-24
    g = 1 << 24
    x, y = Weight(p*g+2*d*q, q*g), Weight(p*g+3*d*q, q*g)
    a, r = x.a, range(N)

    def cut(k, c):
        """surface of a cube with a loop chi_c that leaves k and 6-k faces"""
        return total(a[i].pw(k)*a[j].pw(6-k)*((i+1)*(j+1)) for i in r for j in r if abs(i-j) <= c <= i+j and (i+j+c) % 2 == 0)

    def cube(z):
        return total(z.a[i].pw(6)*(i+1)**2 for i in r)
    u, v = a[1], a[2]
    caps = total(a[i].pw(4)*total(a[m]*(m+1) for m in (i-1, i+1) if m >= 0).sq() for i in r)
    # states of the cube with free ends: none; one face; two neighbouring faces; three faces round a corner / in a row; one face label 2; two opposite faces
    box4 = cube(x).sq()+u.pw(4)*cut(5, 1).sq()*6+u.pw(6)*cut(4, 1).sq()*12+(u.pw(6)*4+u.pw(8)*6)*cut(3, 1).sq()+v.pw(4)*cut(5, 2).sq()*6+u.pw(8)*caps.sq()*3
    dx = Weight(2*x.p, x.q)
    rg = ring([y.a[n].pw(4) for n in range(N)], x)
    la, lx = ladder(x, y, dx), ladder(x, x, dx)
    to = torus(x, lx, dx)
    s = (ln(box4)+x.lc*24)*256-(ln(cube(y)+TINY)+y.lc*6)*256-(ln(rg)+x.lc*4+y.lc*16)*64-(ln(la)+x.lc*32+y.lc*32)*16-(ln(to)+x.lc*192)*4-w.lc*1536
    return s.bot()

