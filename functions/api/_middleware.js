/* /api/* altındaki her istek önce buradan geçer: kaynak, yöntem ve hız denetimi (functions/_ortak/guvenlik.js). */
import { koru } from '../_ortak/guvenlik.js';
export const onRequest = koru;
