// SeabedAI colours for canvas, D3 and WebGL code, which can't read CSS variables.

export type ColorMode = 'dark' | 'light';

export const SEABEDAI_COLORS = {
  dark: {
    signature: '#00338F',
    sea: '#026BE3',
    electric: '#00CCFF',
    aqua: '#45D6C5',
    ice: '#E8F2F6',
    abyss: '#04111A',
    trench: '#0A1B26',
    hull: '#112532',
    deep: '#01080D',
    ok: '#4ADE80',
    warn: '#FBBF24',
    alert: '#F87171',
    info: '#A5B4FC',
    'ok-mark': '#4ADE80',
    'warn-mark': '#FBBF24',
    'alert-mark': '#F87171',
    'on-mark': '#04111A',
    mist: '#8B9FAD',
    shade: '#000000',
  },
  light: {
    signature: '#00338F',
    sea: '#026BE3',
    electric: '#0079A8',
    aqua: '#00857A',
    ice: '#0A1A25',
    abyss: '#EEF4F7',
    trench: '#FFFFFF',
    hull: '#FFFFFF',
    deep: '#01080D',
    ok: '#15803D',
    warn: '#B45309',
    alert: '#C8323F',
    info: '#4F46E5',
    'ok-mark': '#16A34A',
    'warn-mark': '#F59E0B',
    'alert-mark': '#DC2626',
    'on-mark': '#FFFFFF',
    mist: '#566A7A',
    shade: 'rgba(10, 26, 37, 0.4)',
  },
} as const satisfies Record<ColorMode, Record<string, string>>;

// Live dots by day use the solid mark green, brighter than text-safe ok.
export const LIVE_MARK_LIGHT = SEABEDAI_COLORS.light['ok-mark'];

export const colorsFor = (mode: ColorMode) => SEABEDAI_COLORS[mode];
