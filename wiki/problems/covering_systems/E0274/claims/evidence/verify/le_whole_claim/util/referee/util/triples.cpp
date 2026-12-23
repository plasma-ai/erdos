// Enumerate divisor up-sets and all triples in the truncated shell.
// Input rows are f r followed by the local indices of f (one set per line).
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <vector>
using namespace std;
using Bits = uint64_t;
using Value = int64_t;
using Set = array<Bits, 3>;

void check(bool ok) {
    if (!ok) throw runtime_error("invalid input or exhausted bit capacity");
}

vector<int> divisors(int n) {
    vector<int> v;
    for (int d=1; d<=n; d++)
        if (n%d==0) v.push_back(d);
    return v;
}

struct Row {
    Bits mask;
    int mass;
    Set a{}, b{}, c{};
};

int main() {
    string line;
    while (getline(cin,line)) {
        istringstream in(line);
        int f,r;
        check(bool(in >> f >> r) && f>1 && r>=1 && Value(f)*r<=40320);
        const int n=f*r;
        vector<int> ds=divisors(r), targets=divisors(n), local;
        check(ds.size()<64 && targets.size()<=3*64);
        int t;
        while (in>>t) {
            check(t>1 && f%t==0);
            local.push_back(t);
        }
        check(in.eof() && !local.empty());
        // Count residues directly instead of summing totients.
        vector<int> mass(ds.size(),0);
        for (int j=0;j<r;++j) {
            int d=gcd(r,j);
            ++mass[lower_bound(ds.begin(),ds.end(),d)-ds.begin()];
        }
        vector<Row> up{{0,0}};
        for (int j=int(ds.size())-1; j>=0; --j) {
            Bits needed=0;
            for (int k=j+1; k<int(ds.size()); ++k)
                if (ds[k]%ds[j]==0) needed |= Bits(1)<<k;
            int size=int(up.size());
            for (int k=0; k<size; ++k) {
                Row x=up[k];
                if ((needed & x.mask)!=needed) continue;
                x.mask |= Bits(1)<<j;
                x.mass+=mass[j];
                for (int d:local) {
                    int u=d*ds[j];
                    int p=int(lower_bound(targets.begin(),targets.end(),u)-targets.begin());
                    check(p<int(targets.size()) && targets[p]==u);
                    auto &y=(d==5 ? x.a : d%5 ? x.b : x.c);
                    y[p/64] |= Bits(1)<<(p%64);
                }
                up.push_back(x);
            }
        }
        Value top=0, bot=1, count=0;
        Bits a=0,b=0,u=0;
        for (const Row &z:up) {
            if (!z.mask) continue;
            vector<Row> sub;
            for (const Row &x:up) if (!(x.mask & ~z.mask)) sub.push_back(x);
            count+=Value(sub.size())*sub.size();
            for (const Row &x:sub) {
                Value ca=0;
                Set free{};
                for (int j=0;j<3;j++) {
                    Bits hit=x.a[j]|z.c[j];
                    free[j]=~hit;
                    while (hit) {
                        ca+=n/targets[64*j+countr_zero(hit)];
                        hit &= hit-1;
                    }
                }
                for (const Row &y:sub) {
                    Value num=ca;
                    Value den=Value(f)*max(z.mass,x.mass+y.mass);
                    for (int j=0;j<3;j++) {
                        Bits hit=y.b[j] & free[j];
                        while (hit) {
                            num+=n/targets[64*j+countr_zero(hit)];
                            hit &= hit-1;
                        }
                    }
                    if (top*den<num*bot) {
                        top=num; bot=den;
                        a=x.mask; b=y.mask; u=z.mask;
                    }
                }
            }
        }
        Value h=gcd(top,bot);
        cout << f << ' ' << r << ' ' << up.size() << ' ' << count << ' '
             << top/h << '/' << bot/h << ' ' << a << ' ' << b << ' ' << u << '\n';
    }
}
