// Integer polynomial evaluation and rectangle counts, one angle row at a time.
// Bounds and input conventions are in ../estimates.md.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

using I = int64_t;
using Wide = __int128;
using Byte = uint8_t;
using namespace std;

#include "lattice.h"

static void require(bool condition) {
    if (!condition) {
        cerr << "invalid input\n";
        exit(1);
    }
}

struct Vertex {
    int y, a, b;
};
struct Box {
    array<int,8> corners;
    int count = 0;
};

int main() {
    ios::sync_with_stdio(false);
    cin.exceptions(ios::failbit | ios::badbit);
    int bits, n, r, s, t, m, number;
    cin >> bits >> n >> r >> s >> t >> m >> number;
    require(bits == 50 || bits == 24);
    require((n == 6 || n == 7) && (r == 5 || r == 7));
    require(s == 8 || s == 16 || s == 32 || s == 64);
    require(t == 256 || t == 512 || t == 1024);
    require(m == 128 || m == 256 || m == 512);
    require(0 < number && number < 40000);
    I sine[8192];
    for (I &z : sine) {
        cin >> z;
        require(-(1LL<<46) <= z && z <= (1LL<<46));
    }
    const int w = m+1;
    vector<I> cutoff((s+1)*w);
    for (int i = 0; i <= s; ++i) {
        for (int j = 0; j <= m/2; ++j) {
            I z;
            cin >> z;
            require(z > 0);
            cutoff[i*w+m/2+j] = cutoff[i*w+m/2-j] = z;
        }
    }
    vector<Box> boxes(number);
    vector<Vertex> vertices;
    vector<int> ids((s+1)*(2*s+1)*(4*s+1),-1);
    for (Box &box : boxes) {
        int i,j,k;
        cin >> i >> j >> k;
        require(0 <= i && i < s && 0 <= j && j < 2*s && 0 <= k && k < 4*s);
        for (int l = 0; l < 8; ++l) {
            int y = i + (l&1), a = j + ((l>>1)&1), b = k + (l>>2);
            int &id = ids[(y*(2*s+1)+a)*(4*s+1)+b];
            if (id < 0) {
                id = int(vertices.size());
                vertices.push_back({y, a*(1024/s), b*(1024/s)});
            }
            box.corners[l] = id*w;
        }
    }
    // Truncate signed powers of h towards zero in units of 2^-26.
    vector<I> h1(w),h2(w),h3(w),h4(w);
    for (int j = 0; j <= m; ++j) {
        I num = (j-m/2)*r, den = 2*m, scale = 1LL<<26;
        h1[j] = scale*num/den;
        h2[j] = scale*num*num/(den*den);
        h3[j] = scale*num*num*num/(den*den*den);
        h4[j] = I(Wide(scale)*num*num*num*num/(den*den*den*den));
    }

    vector<Byte> previous(w*vertices.size()), current(previous.size());
    vector<Byte> faces(previous.size());
    for (int row = 0; row <= t; ++row) {
        int angle = row*(4096/t);
        for (size_t v = 0; v < vertices.size(); ++v) {
            auto [i,a,b] = vertices[v];
            int f = r == 5 ? 1024 : i*(2304/s);
            int g = r == 5 ? i*(320/s) : 1024;
            int u = n*angle + a;
            Byte *out = current.data() + v*w;
            const I *threshold = cutoff.data() + i*w;
            if (bits == 24) {
                lattice(out,threshold,sine,h1.data(),w,angle,u,b,f,g);
                continue;
            }
            // Shape factors carry 10 fractional bits, sines carry 46.
            // Round each product to 29 fractional bits.
            auto sn = [&](int p, int factor) -> Wide {
                return (factor*sine[p%8192] + (1LL<<26)) >> 27;
            };
            Wide x = sn(u+2048,1024), y = sn(u,1024);
            Wide z = sn(2*angle,f), e = sn(2*angle+2048,f);
            Wide p = sn(u-2*angle,f), q = sn(u-3*angle+b,g);
            // Coefficients of 27D + 108h^6 rounded down to 24 fractional bits.
            I c0 = I((27*y*y*q*q + 4*y*p*p*p) >> 92);
            I c1 = I((54*y*q*z) >> 63);
            I c2 = I((27*z*z - 36*p*p) >> 34);
            I c3 = I((108*x*q) >> 34);
            I c4 = I((108*e) >> 5);
            for (int j = 0; j < w; ++j) {
                I value = c0*(1LL<<26) + c1*h1[j] + c2*h2[j] + c3*h3[j] + c4*h4[j];
                out[j] = value > threshold[j];
            }
        }
        if (row > 0) {
            for (size_t i = 0; i < faces.size(); ++i)
                faces[i] = previous[i] & current[i];
            for (Box &box : boxes) {
                const auto &id = box.corners;
                Byte common[513];
                for (int j = 0; j < w; ++j) {
                    const Byte *v = faces.data()+j;
                    common[j] = v[id[0]] & v[id[1]] & v[id[2]] & v[id[3]]
                              & v[id[4]] & v[id[5]] & v[id[6]] & v[id[7]];
                }
                int sum = 0;
                for (int j = 0; j < m; ++j)
                    sum += common[j] & common[j+1];
                box.count += sum;
            }
        }
        previous.swap(current);
    }
    for (const Box &box : boxes)
        cout << box.count << '\n';
}
