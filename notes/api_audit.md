# WoW Forever API audit for RXPGuides_ForeverSafe (2026-11-30)

Method: Blizzard Forever UI source (github.com/Gethe/wow-ui-source, branch `forever`,
Interface/AddOns/Blizzard_APIDocumentationGenerated/*.lua: HasRestrictions, SecretArguments,
SecretReturns, SecretWhen*, RequiresHardwareEvent) + warcraft.wiki.gg API pages; where docs are
silent, cross-checked that working Forever addons (RXPGuides, ShortestPathForever, Questie) use it.
Blue post 2026-09-15: Midnight "addon disarmament" (secret values) is active in Forever.

## Allowed (no restriction flags; plain values from untainted addon code)
| API | Source | Notes |
|---|---|---|
| UnitFactionGroup(unit) | UnitDocumentation.lua | SecretArguments=AllowedWhenUntainted only |
| UnitLevel(unit) | UnitDocumentation.lua | same |
| UnitRace("player"), UnitClass("player") | UnitDocumentation.lua | SecretWhenUnitIdentityRestricted: not for "player" |
| C_TaxiMap.GetAllTaxiNodes(uiMapID) | TaxiMapDocumentation.lua | only while flight map open |
| C_TaxiMap.GetTaxiNodesForMap(uiMapID) | TaxiMapDocumentation.lua | no flight master needed |
| C_Map.GetBestMapForUnit("player"), C_Map.GetPlayerMapPosition, C_Map.GetMapInfo | MapDocumentation.lua | player/party only |
| C_AddOns.IsAddOnLoaded, C_AddOns.GetAddOnMetadata | AddOnsDocumentation.lua | |
| events TAXIMAP_OPENED, TAXIMAP_CLOSED, ADDON_LOADED | docs | |
| CreateFrame("Frame"), :RegisterEvent, :SetScript, C_Timer.After, event PLAYER_LOGIN | not in fetched docs; used by RXPGuides (269/104/3 uses), SPF, Questie on Forever | |
| RXPGuides.RegisterGuide | RXPGuides addon API | |

## Avoid
- GetTaxiMapID(), NumTaxiNodes/TaxiNodeName/TaxiNodeGetType/TaxiNodePosition: not in Forever docs
  (SPF uses some, but unverified) -> use C_TaxiMap instead.
- C_Map.OpenWorldMap (HasRestrictions=true).
- Known forbidden on Forever (memory): SetRaidTarget, TargetUnit, registering
  COMBAT_LOG_EVENT_UNFILTERED. Hardware-event only: C_LFGList.CreateListing/Search/RemoveListing,
  SendChatMessage CHANNEL/SAY/YELL/EMOTE.
- Never do arithmetic/comparison on values that could be secret; guard with canaccessvalue().

Enforced by tools/build.py: generated/handwritten Lua in the addon may only call names in
ALLOWED_CALLS (build fails otherwise).

## EasyQuest additions (verified 2026-12-01, forever-branch Blizzard_APIDocumentationGenerated)
| API | File | Flags | Shape |
|---|---|---|---|
| C_QuestLog.IsQuestFlaggedCompleted | QuestLogDocumentation | SecretArguments=AllowedWhenUntainted | (questID) -> bool |
| C_QuestLog.GetAllCompletedQuestIDs | QuestLogDocumentation | none | () -> {questID} |
| C_QuestLog.GetNumQuestLogEntries / GetInfo / GetQuestIDForLogIndex / GetLogIndexForQuestID / GetTitleForQuestID | QuestLogDocumentation | SecretArguments | standard |
| C_QuestLog.IsOnQuest / IsComplete / GetQuestObjectives | QuestLogDocumentation | SecretArguments (GetQuestObjectives MayReturnNothing) | (questID) |
| events QUEST_ACCEPTED(questId), QUEST_TURNED_IN(questID,xp,money), QUEST_REMOVED, QUEST_LOG_UPDATE | QuestLogDocumentation | none | |
| UnitXP, UnitXPMax ("player") | UnitDocumentation | AllowedWhenUntainted | -> number |
| events PLAYER_LEVEL_UP, PLAYER_XP_UPDATE | UnitDocumentation | none | |
| C_Container.GetItemCooldown(itemID) | ContainerDocumentation | MayReturnNothing | -> start, duration, enable |
| C_Item.GetItemCount(itemID) | ItemDocumentation | SecretArguments | -> count |
| BAG_UPDATE_DELAYED | ContainerDocumentation | none | |
| GetBindLocation, GetTime, GetMoney, PLAYER_ENTERING_WORLD, ZONE_CHANGED_NEW_AREA, SlashCmdList, UIParent, BackdropTemplate, UIPanelButtonTemplate, UIPanelScrollFrameTemplate | not in the generated docs | used by working Forever addons (RXPGuides, SPF, Questie) | |

Not found: GetXPExhaustion (don't use).

## Settings window / Escape menu (2026-12-02)
| API | Notes |
|---|---|
| hooksecurefunc(GameMenuFrame, "Layout", fn), HideUIPanel(GameMenuFrame), GameMenuFrame.buttonPool:EnumerateActive(), MainMenuFrameButtonTemplate | Blizzard_GameMenu (forever branch); used the same way by EllesmereUI on Forever. Our button is our own frame, never a pooled one (Logout/Quit stay untainted). |
| Slider:SetOrientation / SetThumbTexture(texture), ScrollFrame:SetVerticalScroll / EnableMouseWheel, FontString:GetStringHeight | plain widget methods |

## Bag glow (2026-12-02)
Frame/texture widget methods only (SetTexture with the client's TEXTURE_ITEM_QUEST_BORDER / _BANG; the first version also
used CreateAnimationGroup, SetBlendMode, SetVertexColor, IsVisible), item buttons' GetBagID/GetID, C_Container.GetContainerItemID (pcall), hooksecurefunc on
container frames' UpdateItems, and EllesmereUIBags' public EUI_Bags.RegisterItemOverlayIcon. No restricted APIs; the
glows are our own child frames, nothing is written onto the secure item buttons.
