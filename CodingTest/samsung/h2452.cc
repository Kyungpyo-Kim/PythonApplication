#ifndef _CRT_SECURE_NO_WARNINGS
#define _CRT_SECURE_NO_WARNINGS
#endif

#include <stdio.h>

#define CMD_INIT (100)
#define CMD_ADD (200)
#define CMD_ERASE (300)
#define CMD_WATCH (400)
#define CMD_SUGGEST (500)

// Solve problem
#include <iostream>
#include <queue>
#include <set>
#include <tuple>

struct RESULT {
  int cnt;
  int IDs[5];
};

using namespace std;
using Movie = tuple<int, int, int, int>; // movie id, genre, total, n_movie
using MovieHash = unordered_map<int, Movie>;
using WatchHash = set<tuple<int, int>>; // user id, movie id
using WatchedMovie =
    priority_queue<tuple<int, int, int>>; // score, movie cnt, genre

int n_user = 0;
int n_movie = 0;
MovieHash m_hash;
WatchHash w_hash;
WatchedMovie wms[10001];

void init(int N) {
  n_user = N;
  return;
}

int add(int mID, int mGenre, int mTotal) {
  if (m_hash.find(mID) != m_hash.end()) {
    return 0;
  }

  m_hash[mID] = {mID, mGenre, mTotal, n_movie};
  n_movie++;

  return 1;
}

int erase(int mID) {
  if (m_hash.find(mID) == m_hash.end()) {
    return 0;
  }

  m_hash.erase(mID);
  return 1;
}

int watch(int uID, int mID, int mRating) {
  if (w_hash.find({uID, mID}) != w_hash.end() ||
      m_hash.find(mID) == m_hash.end()) {
    return 0;
  }

  w_hash.insert({uID, mID});
  get<2>(m_hash[mID]) += mRating;

  return 1;
}

RESULT suggest(int uID) {
  RESULT res;

  res.cnt = -1;

  return res;
}

// struct RESULT
// {
//     int cnt;
//     int IDs[5];
// };

// extern void init(int N);
// extern int add(int mID, int mGenre, int mTotal);
// extern int erase(int mID);
// extern int watch(int uID, int mID, int mRating);
// extern RESULT suggest(int uID);

static bool run() {
  int Q, N;
  int mID, mGenre, mTotal, mRating, uID;

  int ret = -1, cnt, ans;

  RESULT res;

  scanf("%d", &Q);

  bool okay = false;

  for (int q = 0; q < Q; ++q) {
    int cmd;
    scanf("%d", &cmd);

    switch (cmd) {
    case CMD_INIT:
      scanf("%d", &N);
      init(N);
      okay = true;
      break;
    case CMD_ADD:
      scanf("%d %d %d", &mID, &mGenre, &mTotal);
      ret = add(mID, mGenre, mTotal);
      scanf("%d", &ans);
      cout << "add ret: " << ret << " ans: " << ans << endl;
      if (ret != ans)
        okay = false;
      break;
    case CMD_ERASE:
      scanf("%d", &mID);
      ret = erase(mID);
      scanf("%d", &ans);
      cout << "erase ret: " << ret << " ans: " << ans << endl;
      if (ret != ans)
        okay = false;
      break;
    case CMD_WATCH:
      scanf("%d %d %d", &uID, &mID, &mRating);
      ret = watch(uID, mID, mRating);
      scanf("%d", &ans);
      cout << "watch ret: " << ret << " ans: " << ans << endl;
      if (ret != ans)
        okay = false;
      break;
    case CMD_SUGGEST:
      scanf("%d", &uID);
      res = suggest(uID);
      scanf("%d", &cnt);
      if (res.cnt != cnt)
        okay = false;
      for (int i = 0; i < cnt; ++i) {
        scanf("%d", &ans);
        if (res.IDs[i] != ans)
          okay = false;
      }
      break;
    default:
      okay = false;
      break;
    }
  }

  return okay;
}

int main() {
  setbuf(stdout, NULL);
  // freopen("sample_input.txt", "r", stdin);

  int TC, MARK;

  scanf("%d %d", &TC, &MARK);
  TC = 1;
  for (int tc = 1; tc <= TC; ++tc) {
    int score = run() ? MARK : 0;
    printf("#%d %d\n", tc, score);
  }

  return 0;
}