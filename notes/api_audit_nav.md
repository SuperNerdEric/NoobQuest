# Embedded ShortestPathForever (Nav/) API audit — 2026-11-30

Inventory: ~150 distinct Blizzard APIs called by SPF 1.51.4 code (Data/ and Nav/ data excluded).
Checked against the forever-branch Blizzard_APIDocumentationGenerated docs (two research passes).

## Restricted
- CreateSecureDelegate: FrameScriptDocumentation has HasRestrictions=true, SecureHooksAllowed=false.
  SPF only calls it after checking type(CreateSecureDelegate) == "function", with a plain fallback
  (UI/Canvas.lua map-pin pass-through, UI/Settings.lua, Libs/ForeverCore/UI/SettingsSections.lua).

## Conditionally secret (can return secret values when the client restricts them)
UnitGUID, UnitName, UnitIsUnit, UnitPowerMax, GetUnitSpeed (SecretWhenUnitStatsRestricted),
C_Spell.GetSpellCooldown (SecretWhenCooldownsRestricted), C_UnitAuras.GetPlayerAuraBySpellID
(SecretWhenUnitAuraRestricted, RequiresNonSecretAura).

## Verified present, no restriction flags
C_AddOns.*, C_DeathInfo.GetCorpseMapPosition, C_EncodingUtil.*, C_Item.*, C_Map.* (user waypoint,
world/map position conversion), C_Minimap.GetViewRadius, C_MountJournal.*, C_NamePlate.*,
C_Navigation.* (InGameNavigationDocumentation), C_QuestLog.*, C_Spell.*, C_SpellBook.*,
C_SuperTrack.* (SuperTrackManagerDocumentation), C_TaxiMap.*, C_Texture.GetAtlasInfo
(TextureUtilsDocumentation), C_Timer.After/NewTicker (UITimerDocumentation),
C_TradeSkillUI.GetTradeSkillDisplayName, C_XMLUtil.GetTemplateInfo, GetCVar/GetCVarBool,
UnitExists, UnitCanAttack, IsFalling, IsSwimming, UnitPosition, UnitOnTaxi, UnitIsDeadOrGhost,
UnitIsGhost, UnitIsPlayer, IsInInstance, GetInstanceInfo, IsShift/Alt/Control/ModifierKeyDown,
IsMouseButtonDown, GetCursorPosition, GetMouseFoci, GetTime, GetServerTime, GetLocale, GetBuildInfo,
GetAddOnMemoryUsage, UpdateAddOnMemoryUsage.

## Not in Blizzard's generated docs (classic-era globals the generator never covers)
CreateFrame, CreateFont, InCombatLockdown, IsLoggedIn, IsInGroup, IsInRaid, GetNumGroupMembers,
GetPlayerFacing, IsPlayerMoving, GetRealZoneText/GetZoneText/GetSubZoneText, GetBindLocation,
GetMinimapShape, GetInventoryItemID/SlotInfo, GetProfessions/GetProfessionInfo, GetQuestUiMapID,
legacy taxi globals (GetTaxiMapID, NumTaxiNodes, TaxiNodeName, TaxiNodeGetType, TaxiGetNodeSlot,
GetNumRoutes), trainer globals, PlaySoundFile, FlashClientIcon, HandleModifiedItemClick,
GetFramesRegisteredForEvent.
Evidence they work on Forever: SPF 1.51.4 is a released, maintained Forever addon that calls them;
RXPGuides and Questie call many of the same; the 1.60.1 API-changes page lists none as removed.

## Not individually checked
Blizzard Lua helpers (GameTooltip_*, Mixin, CreateFromMixins, EventUtil, Menu.ModifyMenu,
TooltipDataProcessor, UiMapPoint, InputUtil, FrameUtil, RaidWarningUtil, SecondsToTime, Clamp...).
These are FrameXML Lua functions, not C API restrictions.

## Known Forever bans
SetRaidTarget, TargetUnit, registering COMBAT_LOG_EVENT_UNFILTERED: grep of the addon is clean.
