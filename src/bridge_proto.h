// Versioned protocol of the GM <-> game bridge.
//
// The same versions and operations are declared in src/gm_bridge.lua; the two
// files are separate languages/toolchains on purpose, so tools/check_bridge.py
// asserts that they agree. This table is the C side's single source:
//
//   version -> extra INSERT columns -> how many extra[] values to bind
//
// Adding an operation means adding one row here, one row in the Lua queue
// table, and bumping BRIDGE_VERSION_MAX. The checker fails if they diverge.
#pragma once

// Highest queue version understood by this GM build.
#define BRIDGE_VERSION_MAX 11

typedef struct {
    int version;
    const char *columns;   // extra column list appended to "amount", "" if none
    int values;            // how many entries of the caller's extra[] to bind
} BridgeOp;

static const BridgeOp kBridgeOps[] = {
    {1,  "", 0},
    {2,  "", 0},
    {3,  "", 0},
    {4,  ",amount_sp2,amount_tp,amount_tp2", 3},
    {5,  "", 0},
    {6,  ",amount_point", 1},
    {7,  "", 0},
    {8,  "", 0},
    {9,  ",amount_exp", 1},
    {10, ",amount_win,amount_point", 2},
    {11, ",amount_slot", 1},
};

static inline const BridgeOp *bridge_op(int version) {
    int count = (int)(sizeof(kBridgeOps) / sizeof(kBridgeOps[0]));
    for (int i = 0; i < count; ++i) {
        if (kBridgeOps[i].version == version) return &kBridgeOps[i];
    }
    return 0;
}
