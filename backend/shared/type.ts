export type Diet = 'any'|'vegan'|'vegetarian'|'halal'|'kosher'|'gluten_free';
export type Price = 'any'|'$'|'$$'|'$$$'|'$$$$';


export interface FoodSearchInput {
q?: string; // free text: "spicy ramen", "vegan burger"
cuisine?: string[]; // ["korean","indian"]
diet?: Diet; // constraint
maxKcal?: number | null; // e.g., 300
maxDistanceKm?: number; // e.g., 5
price?: Price; // budget
openNow?: boolean; // only show open now
userLat: number; // from device
userLng: number; // from device
}


export interface FoodOption {
id: string;
name: string;
address: string;
distanceKm: number;
rating: number | null;
reviewCount: number | null;
price?: Price;
phone?: string;
website?: string;
photoUrl?: string;
tags: string[]; // e.g., ['spicy','vegan','korean']
kcalEstimate?: number; // null if unknown
kcalSource?: 'official'|'estimated'|null;
}