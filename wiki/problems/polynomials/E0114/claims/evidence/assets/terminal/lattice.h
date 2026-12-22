// Directed integer endpoints in units of 2^-24.
// An interval operator rounds at the end of each product or quotient.
struct Pair {
    I lo, hi;
    Pair operator*(Pair v) const {
        auto p = minmax({lo*v.lo, lo*v.hi, hi*v.lo, hi*v.hi});
        return {p.first >> 24, -((-p.second) >> 24)};
    }
    Pair operator+(Pair v) const { return {lo+v.lo, hi+v.hi}; }
    Pair operator-(Pair v) const { return {lo-v.hi, hi-v.lo}; }
    Pair square() const {
        I a = max({I(0),lo,-hi}), b = max(-lo,hi);
        return {a*a >> 24, -((-b*b) >> 24)};
    }
    Pair scale(I k, I d = 1) const {
        return {(lo*k - (lo < 0 ? d-1 : 0))/d, (hi*k + (hi > 0 ? d-1 : 0))/d};
    }
};

static void lattice(Byte *out, const I *threshold, const I *sine, const I *h1,
                    int w, int angle, int u, int b, int f, int g) {
    auto sn = [&](int p) {
        int j = p%8192;
        I l = sine[j] >> 22;
        return Pair{l, l + (j%2048 != 0)};
    };
    Pair F{I(f)<<14,I(f)<<14}, G{I(g)<<14,I(g)<<14};
    Pair x = sn(u+2048), y = sn(u);
    Pair z = F*sn(2*angle), e = F*sn(2*angle+2048);
    Pair p = F*sn(u-2*angle), q = G*sn(u-3*angle+b);
    Pair a = y*q;
    Pair c[] = {a.square() + (y*p*p*p).scale(4,27), (a*z).scale(2),
                z.square() - p.square().scale(4,3), (x*q).scale(4), e.scale(4)};
    for (int j = 0; j < w; ++j) {
        I h = abs(h1[j] >> 2);
        I value = (-4*h*h) >> 24;
        for (int k = 4; k >= 0; --k) {
            if (k < 4)
                value = (value*h) >> 24;
            value += ((k&1) && h1[j] < 0) ? -c[k].hi : c[k].lo;
        }
        out[j] = value > threshold[j];
    }
}
