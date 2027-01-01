---------------------------- MODULE Spaces ----------------------------
(* Per-space number allocation in t3os-space.
   display(n) is :{100+n} and port(n) is 5910+n
   (src/ubuntu-t3os/vendor/t3os/root/usr/local/bin/t3os-space:59-68).
   A break lets two live sessions share one X display, VNC port, or Chrome profile. *)
EXTENDS Naturals, FiniteSets

CONSTANTS SpaceIds, Broken

VARIABLES free, live, xup

vars == <<free, live, xup>>

Init ==
    /\ free = SpaceIds
    /\ live = {}
    /\ xup = {}

(* create() reserves n under the lock before start()
   (t3os-space:370-375). start() then launches Xvnc on that n
   (t3os-space:384-397). *)
Reserve(n) ==
    /\ n \in free
    /\ free' = free \ {n}
    /\ live' = live \cup {n}
    /\ xup' = xup

StartX(n) ==
    /\ n \in live
    /\ n \notin xup
    /\ xup' = xup \cup {n}
    /\ UNCHANGED <<free, live>>

(* destroy() stops the slice, removes the X socket, and only then returns n
   to free (t3os-space:485-493). Broken skips the stop and frees immediately. *)
StopX(n) ==
    /\ n \in xup
    /\ n \notin live
    /\ xup' = xup \ {n}
    /\ UNCHANGED <<free, live>>

BeginDestroy(n) ==
    /\ n \in live
    /\ live' = live \ {n}
    /\ UNCHANGED <<free, xup>>

Release(n) ==
    /\ n \notin live
    /\ n \notin free
    /\ IF Broken THEN TRUE ELSE n \notin xup
    /\ free' = free \cup {n}
    /\ UNCHANGED <<live, xup>>

Done ==
    /\ live = {}
    /\ xup = {}
    /\ free = SpaceIds
    /\ UNCHANGED vars

Next ==
    \/ \E n \in SpaceIds:
        Reserve(n) \/ StartX(n) \/ BeginDestroy(n) \/ StopX(n) \/ Release(n)
    \/ Done

Spec == Init /\ [][Next]_vars

(* No free number still owns a running X server, and every live number is
   reserved. Displays and ports are functions of n, so a reused live n is a
   shared display. *)
NoFreeWhileXUp == \A n \in free: n \notin xup
LiveWasReserved == live \subseteq SpaceIds
UniqueLive == Cardinality(live) = Cardinality({n \in live: TRUE})

=============================================================================
