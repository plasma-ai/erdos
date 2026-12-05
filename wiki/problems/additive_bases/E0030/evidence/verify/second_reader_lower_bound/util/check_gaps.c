/*
 * Large-range check of h(N) >= sqrt(N+1) - (11/25)(N+1)^(1/4) log(N+1)
 * through Bose's bound h(N) >= p, p the largest prime with p^2 - 1 <= N.
 *
 * Build: cc -O2 -o check_gaps check_gaps.c -lm
 * Run:   ./check_gaps P NDIRECT
 *
 * Part 1 (gap check). A segmented sieve lists the primes up to P. For each
 * pair of consecutive primes p < q, Bose's bound is p on the N-range
 * [p^2 - 1, q^2 - 2]. The right side rises with N (its derivative in
 * y = sqrt(N+1) is 1 - (22/25)(log y + 2)/(2 sqrt y) >= 1 - 22/25 > 0 for
 * y >= 1), so the range is covered exactly when p >= rhs at N = q^2 - 2,
 * that is when p >= y - (22/25) sqrt(y) log y with y = sqrt(q^2 - 1).
 * The program records the least slack p - rhs and the largest ratio
 * (y - p) / ((22/25) sqrt(y) log y); a ratio below 1 means covered.
 *
 * Part 2 (direct check). For every N from 3 to NDIRECT it compares the
 * largest prime p <= sqrt(N+1) with the right side at N, with no use of
 * monotonicity.
 *
 * Doubles suffice: away from the small primes (checked exactly by
 * check_small.py) the slack is many orders above the rounding error, and
 * the program prints the least slack so this can be seen.
 */
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define SEG (1u << 22) /* odd numbers per segment */

static double rhs_y(double y) { return y - 0.88 * sqrt(y) * log(y); }

int main(int argc, char **argv) {
  if (argc < 3) {
    fprintf(stderr, "usage: %s P NDIRECT\n", argv[0]);
    return 2;
  }
  uint64_t P = strtoull(argv[1], NULL, 10);
  uint64_t ndirect = strtoull(argv[2], NULL, 10);

  /* base primes up to sqrt(P) */
  uint64_t r = (uint64_t)sqrt((double)P) + 2;
  char *small = calloc(r + 1, 1);
  uint64_t *base = malloc(sizeof(uint64_t) * (r + 1));
  size_t nbase = 0;
  for (uint64_t i = 2; i <= r; i++) {
    if (!small[i]) {
      base[nbase++] = i;
      for (uint64_t j = i * i; j <= r; j += i) small[j] = 1;
    }
  }

  /* direct-check prime list: primes up to sqrt(ndirect + 1) + 2 */
  uint64_t dlim = (uint64_t)sqrt((double)ndirect + 1.0) + 2;

  uint64_t count = 1; /* the prime 2 */
  uint64_t prev = 2;
  uint64_t maxgap = 0, maxgap_at = 0;
  double worst_ratio = -1, worst_ratio_q = 0;
  double worst_slack = 1e300, worst_slack_q = 0;
  double worst_ratio_big = -1, worst_ratio_big_q = 0; /* q > 1414 */
  double worst_slack_big = 1e300, worst_slack_big_q = 0;
  uint64_t failures = 0;

  uint64_t *dprimes = malloc(sizeof(uint64_t) * (dlim + 2));
  size_t ndp = 0;
  dprimes[ndp++] = 2;

  unsigned char *seg = malloc(SEG);
  /* segment covers odd numbers lo, lo+2, ..., lo + 2(SEG-1) */
  for (uint64_t lo = 3; lo <= P; lo += 2 * (uint64_t)SEG) {
    memset(seg, 0, SEG);
    uint64_t hi = lo + 2 * ((uint64_t)SEG - 1);
    for (size_t k = 1; k < nbase; k++) { /* skip 2 */
      uint64_t b = base[k];
      if (b * b > hi) break;
      uint64_t start = b * b;
      if (start < lo) {
        start = ((lo + b - 1) / b) * b;
        if ((start & 1) == 0) start += b;
      }
      for (uint64_t m = start; m <= hi; m += 2 * b) seg[(m - lo) >> 1] = 1;
    }
    for (uint64_t i = 0; i < SEG; i++) {
      if (seg[i]) continue;
      uint64_t q = lo + 2 * i;
      if (q > P) break;
      count++;
      if (q <= dlim) dprimes[ndp++] = q;
      uint64_t g = q - prev;
      if (g > maxgap) {
        maxgap = g;
        maxgap_at = prev;
      }
      double qd = (double)q;
      double y = qd * sqrt(1.0 - 1.0 / (qd * qd)); /* sqrt(q^2 - 1) */
      double slack = (double)prev - rhs_y(y);
      double ratio = (y - (double)prev) / (0.88 * sqrt(y) * log(y));
      if (ratio >= 1.0) failures++;
      if (ratio > worst_ratio) {
        worst_ratio = ratio;
        worst_ratio_q = qd;
      }
      if (slack < worst_slack) {
        worst_slack = slack;
        worst_slack_q = qd;
      }
      if (q > 1414) {
        if (ratio > worst_ratio_big) {
          worst_ratio_big = ratio;
          worst_ratio_big_q = qd;
        }
        if (slack < worst_slack_big) {
          worst_slack_big = slack;
          worst_slack_big_q = qd;
        }
      }
      prev = q;
    }
  }

  printf("== gap check, primes up to %llu ==\n", (unsigned long long)P);
  printf("primes counted: %llu, largest: %llu\n", (unsigned long long)count,
         (unsigned long long)prev);
  printf("largest gap: %llu after %llu\n", (unsigned long long)maxgap,
         (unsigned long long)maxgap_at);
  printf("covers N from 3 to q^2 - 2 = %.6e\n", (double)prev * (double)prev);
  printf("pairs with ratio >= 1 (uncovered ranges): %llu\n",
         (unsigned long long)failures);
  printf("largest ratio: %.9f at q=%.0f (N=q^2-2)\n", worst_ratio,
         worst_ratio_q);
  printf("least slack: %.9f at q=%.0f (N=q^2-2)\n", worst_slack,
         worst_slack_q);
  printf("q > 1414: largest ratio %.9e at q=%.0f, least slack %.3f at q=%.0f\n",
         worst_ratio_big, worst_ratio_big_q, worst_slack_big,
         worst_slack_big_q);

  /* direct check */
  uint64_t dfail = 0, first_fail = 0;
  double dworst = 1e300;
  uint64_t dworst_n = 0;
  double dworst120 = 1e300;
  uint64_t dworst120_n = 0;
  size_t k = 0; /* dprimes[k] is the largest prime with p^2 - 1 <= N */
  for (uint64_t N = 3; N <= ndirect; N++) {
    while (k + 1 < ndp && dprimes[k + 1] * dprimes[k + 1] - 1 <= N) k++;
    double M = (double)N + 1.0;
    double rh = sqrt(M) - 0.44 * sqrt(sqrt(M)) * log(M);
    double s = (double)dprimes[k] - rh;
    if (s < 0) {
      if (!dfail) first_fail = N;
      dfail++;
    }
    if (s < dworst) {
      dworst = s;
      dworst_n = N;
    }
    if (N >= 120 && s < dworst120) {
      dworst120 = s;
      dworst120_n = N;
    }
  }
  printf("== direct check, N = 3 .. %llu ==\n", (unsigned long long)ndirect);
  printf("failures: %llu (first at %llu)\n", (unsigned long long)dfail,
         (unsigned long long)first_fail);
  printf("least slack: %.9f at N=%llu\n", dworst,
         (unsigned long long)dworst_n);
  printf("least slack, N >= 120: %.9f at N=%llu\n", dworst120,
         (unsigned long long)dworst120_n);
  return 0;
}
