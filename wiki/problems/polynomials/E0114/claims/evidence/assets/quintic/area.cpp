// Self-contained five-dimensional grid counter, driven by check.py.
#include <algorithm>
#include <array>
#include <bit>
#include <cfenv>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <vector>

using namespace std;
using Int = int64_t;
using Word = uint64_t;
constexpr Int S = Int(1) << 24;
constexpr int period = 8192;

void check(bool condition) {
    if (!condition) {
        cerr << "Invalid grid or arithmetic assumption\n";
        exit(1);
    }
}

// Enclose arithmetic in units of 1/S. C++20 signed right shift rounds down.
struct Range {
    Int l, u;
    Range scale(Int k) const {
        return {l*k, u*k};
    }
    Range divide(Int k) const {
        return {l/k - (l%k < 0), u/k + (u%k > 0)};
    }
    Range square() const {
        Int a = max({Int(0), l, -u}), b = max(u, -l);
        return {(a*a) >> 24, (b*b + S-1) >> 24};
    }
};

Range point(Int v) {
    return {v, v};
}

Range operator+(Range x, Range y) {
    return {x.l+y.l, x.u+y.u};
}

Range operator*(Range x, Range y) {
    auto [lo, hi] = minmax({x.l*y.l, x.u*y.l, x.l*y.u, x.u*y.u});
    return {lo >> 24, (hi + S-1) >> 24};
}

struct Node {
    Range coarse;
    double fine;
};

Node sine[period];

Node sn(int index) {
    return sine[index % period];
}

Node cs(int index) {
    return sn(index + period/4);
}

struct Mesh {
    bool first;
    int Q, A, B, K, M;
    Int dq, H, dh;
};

struct Cost {
    Int grid;
    double audit, cubic;
};

// Enclose all incident cells from a vertex, independently of their status.
Cost cost(const Mesh &m, int q, Int ht) {
    Int qhigh = min(m.Q, q+1)*m.dq;
    auto f = point(m.first ? S : qhigh), g = point(m.first ? qhigh : S);
    auto r = point(min(m.H, abs(ht)+m.dh)), v = point(max(Int(0), abs(ht)-m.dh));
    auto w = g.square() + (f.square()*f).scale(4).divide(27);
    auto fr = f*g*r, f2r2 = f.square()*r.square(), gr3 = g*(r.square()*r);
    auto theta = w.scale(196) + fr.scale(162) + f2r2.scale(64)
               + gr3.scale(196) + (f*r.square().square()).scale(16);
    auto alpha = w.scale(16) + fr.scale(8) + f2r2.scale(16).divide(3) + gr3.scale(16);
    auto beta = g.square().scale(4) + fr.scale(2) + gr3.scale(4);
    auto shape = m.first ? point(2*S) : r.square().scale(2) + f.scale(8).divide(9);
    auto pos = (f*r.square()).scale(48) + (g*r).scale(24) + f.square().scale(2);
    auto height = point(max(Int(0), pos.u - 120*v.square().square().l));
    auto allowance = theta.scale(10).divide(8*m.K*m.K)
                   + alpha.scale(10).divide(32*m.A*m.A) + beta.scale(10).divide(8*m.B*m.B)
                   + (shape*point(m.dq).square()).divide(8)
                   + (height*point(m.dh).square()).divide(8);

    double F = double(f.l)/S, G = double(g.l)/S, R = double(r.l)/S, V = double(v.l)/S;
    double F2 = F*F, R2 = R*R, R3 = R2*R, R4 = R2*R2;
    double W = G*G + (4.0/27)*F2*F;
    double T = 196*W + 162*F*G*R + 64*F2*R2 + 196*G*R3 + 16*F*R4;
    double A = 16*W + 8*F*G*R + (16.0/3)*F2*R2 + 16*G*R3;
    double B = 4*G*G + 2*F*G*R + 4*G*R3;
    double Q = m.first ? 2 : 2*R2 + (8.0/9)*F;
    double H = max(0.0, 48*F*R2 + 24*G*R + 2*F2 - 120*(V*V)*(V*V));
    double dq = double(m.dq)/S, dh = double(m.dh)/S;
    double value = ((79.0/8)*(T/(m.K*m.K) + A/(4*m.A*m.A) + B/(m.B*m.B))
                  + Q*dq*dq + H*dh*dh)/8;
    // Separate reproduction of the binary64 estimate and a discriminant
    // check against the larger, integer-only allowance with a guard.
    return {allowance.u, value+0x1p-25, double(allowance.u)/S+0x1p-23};
}

using Words = array<Word, 5>;
using Marks = array<Words, 3>;
struct Point {
    int q, a, b;
};

Marks evaluate(const Mesh &m, Point p, int k, const Cost *bound) {
    Int value = p.q*m.dq;
    int t = k*(4096/m.K), a = p.a*(2048/m.A), b = p.b*(4096/m.B);
    auto x = cs(5*t+a), y = sn(5*t+a);
    auto real = cs(3*t+a), imag = sn(3*t+a), s = sn(2*t+a+b);
    auto u = cs(2*t), v = sn(2*t);

    Range f = point(m.first ? S : value), g = point(m.first ? value : S);
    Range j = f*imag.coarse, c = g*s.coarse, z = f*v.coarse, yc = y.coarse*c;
    Int even0 = yc.square().l + (y.coarse*j*j*j).scale(4).divide(27).l;
    Int even2 = z.square().l - j.square().scale(4).divide(3).u;
    Int even4 = 4*(f*u.coarse).l;
    Range odd1 = (yc*z).scale(2), odd3 = (x.coarse*c).scale(4);

    double F = double(f.l)/S, G = double(g.l)/S;
    double Y = y.fine, X = x.fine, C = G*s.fine, J = F*imag.fine, R = F*real.fine;
    double Z = F*v.fine, U = F*u.fine;
    double base = (4.0/27)*Y*J*J*J;
    double middle = (4.0/3)*J*J;

    Marks result{};
    for (int i = 0; i <= m.M; ++i) {
        Int raw = i*m.dh - m.H, r = abs(raw);
        Int w = even4 + ((-4*r*r) >> 24);
        w = ((w*r) >> 24) + (raw < 0 ? -odd3.u : odd3.l);
        w = ((w*r) >> 24) + even2;
        w = ((w*r) >> 24) + (raw < 0 ? -odd1.u : odd1.l);
        w = ((w*r) >> 24) + even0;

        double h = double(raw)/S, h2 = h*h;
        double l = h*Z + Y*C;
        double factored = l*l + base + h2*(h*(4*X*C)-middle+4*h2*(U-h2));

        // Discriminant of the cubic with coefficients (Y,B,D,E).
        double B = 3*h*X, D = J-3*h2*Y, E = C+h*R-h*h2*X;
        double L = B*B-3*Y*D, M = B*D-9*Y*E, N = D*D-3*B*E;
        double direct = (M*M - 4*L*N)/81;
        result[0][i/64] |= Word(w > bound[i].grid) << (i%64);
        result[1][i/64] |= Word(factored > bound[i].audit) << (i%64);
        result[2][i/64] |= Word(direct > bound[i].cubic) << (i%64);
    }
    if (p.q == 0 && p.a == m.A && p.b == 0 && k == 0) {
        // At alpha = pi/2, beta = theta = 0 the exact expressions are
        // 4(1/3-h^2)^3 in A and 1-4h^6 in B.
        for (const auto &words : result) {
            check((words[0] & 1) == 0 && (words[m.M/64] & 1) == 0);
            check((words[m.M/128] & 1) != 0);
        }
    }
    if (!m.first && p.q == 0 && p.a == 0 && p.b == m.B/2 && k == 0) {
        // D = 4h^3(1-h^3) distinguishes opposite signs at |h| = 3/4.
        for (const auto &words : result) {
            int i = m.M/4;
            check(((words[i/64] >> (i%64)) & 1) == 0);
            i *= 3;
            check(((words[i/64] >> (i%64)) & 1) != 0);
        }
    }
    return result;
}

struct Box {
    array<int, 8> face;
    array<int, 3> total{};
};

void cover(bool first) {
    vector<Point> active;
    for (int q = 0; q < 8; ++q)
        for (int a = 0; a < 16; ++a)
            for (int b = 0; b < 32; ++b)
                active.push_back({q,a,b});
    for (int level = 0; !active.empty(); ++level) {
        check(level <= 2);
        int qmax = 8 << level, M = level ? 256 : 128;
        Int H = first ? 5*S/4 : 3*S/2;
        Int top = first ? 11*S/32 : 33*S/16;
        Mesh m{first,qmax,2*qmax,4*qmax,2*M,M,top/qmax,H,2*H/M};
        check(m.dq*m.Q == top && m.dh*m.M == 2*H);
        vector<vector<Cost>> budget(m.Q+1);
        for (int q = 0; q <= m.Q; ++q)
            for (int i = 0; i <= m.M; ++i)
                budget[q].push_back(cost(m, q, i*m.dh - H));

        // Sweep the entire active parameter grid in theta slices.
        vector<int> index((m.Q+1)*(m.A+1)*(m.B+1), -1);
        vector<Point> nodes;
        vector<Box> boxes(active.size());
        for (size_t n = 0; n < active.size(); ++n) {
            auto [q,a,b] = active[n];
            check(q >= 0 && q < m.Q && a >= 0 && a < m.A && b >= 0 && b < m.B);
            for (int j = 0; j < 8; ++j) {
                Point p{q+j/4, a+(j/2)%2, b+j%2};
                int &id = index[(p.q*(m.A+1)+p.a)*(m.B+1)+p.b];
                if (id < 0) {
                    id = int(nodes.size());
                    nodes.push_back(p);
                }
                boxes[n].face[j] = id;
            }
        }

        vector<Marks> previous(nodes.size()), both(nodes.size());
        for (int k = 0; k <= m.K; ++k) {
            for (size_t n = 0; n < nodes.size(); ++n) {
                Point p = nodes[n];
                Marks current = evaluate(m,p,k,budget[p.q].data());
                for (int j = 0; j < 3; ++j)
                    for (int i = 0; i <= m.M/64; ++i)
                        both[n][j][i] = current[j][i] & previous[n][j][i];
                previous[n] = current;
            }
            if (k == 0) continue;
            for (Box &z : boxes) {
                for (int j = 0; j < 3; ++j) {
                    Word carry = 0;
                    for (int i = 0; i <= m.M/64; ++i) {
                        Word good = ~Word(0);
                        for (int id : z.face) good &= both[id][j][i];
                        z.total[j] += popcount(good & ((good << 1) | carry));
                        carry = good >> 63;
                    }
                }
            }
        }

        vector<Point> next;
        char name = first ? 'A' : 'B';
        for (size_t n = 0; n < active.size(); ++n) {
            auto [q,a,b] = active[n];
            auto [grid,audit,cubic] = boxes[n].total;
            cout << name << ' ' << level << ' ' << q << ' ' << a << ' ' << b << ' '
                 << grid << ' ' << audit << ' ' << cubic << '\n';
            if ((first ? 3330*grid <= 742*m.K*m.M : 1998*grid <= 530*m.K*m.M)) {
                for (int t = 0; t < 8; ++t)
                    next.push_back({2*q+t/4, 2*a+(t/2)%2, 2*b+t%2});
            }
        }
        cerr << name << ' ' << level << " tested " << active.size()
             << ", split " << next.size()/8 << '\n';
        active.swap(next);
    }
}

int main() {
    static_assert(numeric_limits<double>::is_iec559 && numeric_limits<double>::digits == 53);
    check(fegetround() == FE_TONEAREST);
    for (auto &s : sine) {
        Int low;
        check(bool(cin >> s.coarse.l >> s.coarse.u >> low));
        s.fine = double(low)*0x1p-46;
    }
    cover(true);
    cover(false);
}
